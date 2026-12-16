// The intro video's frames (work/frames/00000.jpg, 00001.jpg, ...) into an MP4, the picture only (H.264,
// 30 frames a second, 6 Mbit/s unless a third argument says otherwise; a fourth, the video's length in
// seconds, leaves out any frames after it), with macOS's own AVFoundation; nothing to install. mux.swift
// adds the sound.
//
//     swiftc -O encode.swift -o work/encode && work/encode work/frames work/video.mp4 [Mbit/s] [seconds]

import AVFoundation
import Foundation
import ImageIO

let args = CommandLine.arguments
let dir = URL(fileURLWithPath: args.count > 1 ? args[1] : "work/frames")
let out = URL(fileURLWithPath: args.count > 2 ? args[2] : "work/video.mp4")
let fps: Int32 = 30
let mbits = args.count > 3 ? Double(args[3])! : 6

var files = try FileManager.default.contentsOfDirectory(atPath: dir.path).filter { $0.hasSuffix(".jpg") }.sorted()
if args.count > 4 { files = Array(files.prefix(Int((Double(args[4])! * Double(fps)).rounded()))) }
for (i, name) in files.enumerated() where name != String(format: "%05d.jpg", i) {
    fatalError("Frame \(i) is missing (found \(name) in its place).")
}
func load(_ name: String) -> CGImage {
    guard let src = CGImageSourceCreateWithURL(dir.appendingPathComponent(name) as CFURL, nil),
          let img = CGImageSourceCreateImageAtIndex(src, 0, nil) else { fatalError("Couldn't read \(name).") }
    return img
}
guard let first = files.first else { fatalError("No frames in \(dir.path).") }
let w = load(first).width, h = load(first).height

try? FileManager.default.removeItem(at: out)
let writer = try AVAssetWriter(outputURL: out, fileType: .mp4)
let input = AVAssetWriterInput(mediaType: .video, outputSettings: [
    AVVideoCodecKey: AVVideoCodecType.h264,
    AVVideoWidthKey: w,
    AVVideoHeightKey: h,
    AVVideoCompressionPropertiesKey: [
        AVVideoAverageBitRateKey: Int(mbits * 1_000_000),
        AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel,
        AVVideoMaxKeyFrameIntervalKey: 60,
    ],
    AVVideoColorPropertiesKey: [
        AVVideoColorPrimariesKey: AVVideoColorPrimaries_ITU_R_709_2,
        AVVideoTransferFunctionKey: AVVideoTransferFunction_ITU_R_709_2,
        AVVideoYCbCrMatrixKey: AVVideoYCbCrMatrix_ITU_R_709_2,
    ],
])
input.expectsMediaDataInRealTime = false
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [
    kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA,
    kCVPixelBufferWidthKey as String: w,
    kCVPixelBufferHeightKey as String: h,
])
writer.add(input)
guard writer.startWriting() else { fatalError(writer.error?.localizedDescription ?? "Couldn't start writing.") }
writer.startSession(atSourceTime: .zero)

let sRGB = CGColorSpace(name: CGColorSpace.sRGB)!
for (i, name) in files.enumerated() {
    let img = load(name)
    while !input.isReadyForMoreMediaData { Thread.sleep(forTimeInterval: 0.002) }
    var made: CVPixelBuffer?
    CVPixelBufferPoolCreatePixelBuffer(nil, adaptor.pixelBufferPool!, &made)
    guard let buf = made else { fatalError("No pixel buffer for frame \(i).") }
    CVPixelBufferLockBaseAddress(buf, [])
    let ctx = CGContext(data: CVPixelBufferGetBaseAddress(buf), width: w, height: h, bitsPerComponent: 8,
                        bytesPerRow: CVPixelBufferGetBytesPerRow(buf), space: sRGB,
                        bitmapInfo: CGImageAlphaInfo.premultipliedFirst.rawValue | CGBitmapInfo.byteOrder32Little.rawValue)!
    ctx.draw(img, in: CGRect(x: 0, y: 0, width: w, height: h))
    CVPixelBufferUnlockBaseAddress(buf, [])
    guard adaptor.append(buf, withPresentationTime: CMTime(value: CMTimeValue(i), timescale: fps)) else {
        fatalError("Couldn't add frame \(i): \(writer.error?.localizedDescription ?? "")")
    }
}
input.markAsFinished()
let done = DispatchSemaphore(value: 0)
writer.finishWriting { done.signal() }
done.wait()
guard writer.status == .completed else { fatalError(writer.error?.localizedDescription ?? "Couldn't finish.") }
print("\(out.lastPathComponent): \(files.count) frames, \(Double(files.count) / Double(fps)) s, \(w) x \(h)")
