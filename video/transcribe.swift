import Foundation
import Speech
import AVFoundation

@main struct Main {
  static func main() async {
    do {
      for path in CommandLine.arguments.dropFirst() {
      print("## \(path)")
      let url = URL(fileURLWithPath: path)
      let transcriber = SpeechTranscriber(locale: Locale(identifier: "en_US"), transcriptionOptions: [], reportingOptions: [], attributeOptions: [.audioTimeRange, .transcriptionConfidence])
      if let req = try await AssetInventory.assetInstallationRequest(supporting: [transcriber]) {
        FileHandle.standardError.write("installing speech assets\n".data(using: .utf8)!)
        try await req.downloadAndInstall()
      }
      let analyzer = SpeechAnalyzer(modules: [transcriber])
      let file = try AVAudioFile(forReading: url)
      let collect = Task { () -> [String] in
        var out: [String] = []
        for try await r in transcriber.results {
          for run in r.text.runs {
            let w = String(r.text[run.range].characters)
            let tr = run.audioTimeRange
            let c = run.transcriptionConfidence ?? -1
            if let tr { out.append(String(format: "%.2f\t%.2f\t%.2f\t%@", tr.start.seconds, tr.end.seconds, c, w)) }
            else { out.append("?\t?\t\(c)\t\(w)") }
          }
        }
        return out
      }
      try await analyzer.start(inputAudioFile: file, finishAfterFile: true)
      for l in try await collect.value { print(l) }
      }
    } catch { FileHandle.standardError.write("ERR \(error)\n".data(using: .utf8)!); exit(1) }
  }
}
