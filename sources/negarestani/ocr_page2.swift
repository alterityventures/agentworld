// ocr_page2.swift — rotation-aware single-page OCR diagnostic (fixed API).
import Foundation
import PDFKit
import Vision
import AppKit

guard CommandLine.arguments.count >= 3 else {
    print("usage: swift ocr_page2.swift input.pdf pageNum")
    exit(1)
}
let inputURL = URL(fileURLWithPath: CommandLine.arguments[1])
let pageNum = Int(CommandLine.arguments[2])!
guard let doc = PDFDocument(url: inputURL), let page = doc.page(at: pageNum - 1) else { exit(1) }
let mb = page.bounds(for: .mediaBox)
let rot = page.rotation
print("rotation:", rot, "mediaBox:", mb, "cropBox:", page.bounds(for: .cropBox))
let (w, h) = (Int(rot == 90 || rot == 270 ? mb.height : mb.width),
              Int(rot == 90 || rot == 270 ? mb.width : mb.height))
let scale: CGFloat = 3.0
let img = NSImage(size: NSSize(width: CGFloat(w) * scale, height: CGFloat(h) * scale))
img.lockFocus()
let ctx = NSGraphicsContext.current
NSColor.white.setFill()
ctx!.cgContext.fill(CGRect(x: 0, y: 0, width: CGFloat(w) * scale, height: CGFloat(h) * scale))
page.draw(with: .cropBox, to: ctx!.cgContext)
img.unlockFocus()
var rect = CGRect(x: 0, y: 0, width: CGFloat(w) * scale, height: CGFloat(h) * scale)
guard let cgimg = img.cgImage(forProposedRect: &rect, context: nil, hints: nil) else { exit(1) }
print("rendered \(cgimg.width)x\(cgimg.height)")
let request = VNRecognizeTextRequest()
request.recognitionLevel = VNRequestTextRecognitionLevel.accurate
request.recognitionLanguages = ["en-US"]
let handler = VNImageRequestHandler(cgImage: cgimg, options: [:])
try! handler.perform([request])
let obs = request.results ?? []
print("observations:", obs.count)
for o in obs.prefix(25) { print("  ", o.topCandidates(1).first?.string ?? "?") }