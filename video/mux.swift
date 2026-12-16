// The intro video's picture (encode.swift's MP4) and its sound (sound.py's work/sound.m4a) in one MP4,
// both as they are (nothing encoded again), with macOS's own AVFoundation.
//
//     swiftc -O mux.swift -o work/mux && work/mux work/video.mp4 work/sound.m4a "../Lightning Piggy - Colour, Puzzle & Learn intro.mp4"

import AVFoundation
import Foundation

let args = CommandLine.arguments
guard args.count == 4 else { fatalError("mux <video.mp4> <sound.m4a> <out.mp4>") }
let video = AVURLAsset(url: URL(fileURLWithPath: args[1]))
let sound = AVURLAsset(url: URL(fileURLWithPath: args[2]))
let out = URL(fileURLWithPath: args[3])

let both = AVMutableComposition()
let length = try await video.load(.duration)
guard let picture = try await video.loadTracks(withMediaType: .video).first,
      let audio = try await sound.loadTracks(withMediaType: .audio).first else { fatalError("No picture or no sound.") }
let p = both.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid)!
try p.insertTimeRange(CMTimeRange(start: .zero, duration: length), of: picture, at: .zero)
let a = both.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid)!
let heard = try await sound.load(.duration)
try a.insertTimeRange(CMTimeRange(start: .zero, duration: CMTimeMinimum(length, heard)), of: audio, at: .zero)

try? FileManager.default.removeItem(at: out)
guard let export = AVAssetExportSession(asset: both, presetName: AVAssetExportPresetPassthrough) else { fatalError("Can't export.") }
try await export.export(to: out, as: .mp4)
print("\(out.lastPathComponent): \(length.seconds) s, picture and sound")
