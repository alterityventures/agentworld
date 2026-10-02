// ocr_page.swift — OCR ONE page, dump all observations, no semaphore pattern.
import Foundation
import PDFKit
import Vision
import AppKit

guard CommandLine.arguments.count >= 3 else {
    print("usage: swift ocr_page.swift input.pdf pageNum")
    exit(1)
}
let inputURL = URL(fileURLWithPath: CommandLine.arguments[1])
let pageNum = Int(CommandLine.arguments[2])!
guard let doc = PDFDocument(url: inputURL), let page = doc.page(at: pageNum - 1) else { exit(1) }
let bounds = page.bounds(for: .mediaBox)
let scale: CGFloat = 3.0
let img = NSImage(size: NSSize(width: bounds.width * scale, height: bounds.height * scale))
img.lockFocus()
let ctx = NSGraphicsContext.current
NSColor.white.setFill()
ctx?.cgContext.fill(CGRect(x: 0, y: 0, width: bounds.width * scale, height: bounds.height * scale))
page.draw(with: .mediaBox, to: ctx!.cgContext)
img.unlockFocus()
guard let cgimg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { exit(1) }
print("rendered: \(cgimg.width)x\(cgimg.height)")

let request = VNRecognizeTextRequest()
request.recognitionLevel = VNRequestTextRecognitionLevel.accurate
request.recognitionLanguages = ["en-US"]
request.usesLanguageCorrection = true
let handler = VNImageRequestHandler(cgImage: cgimg, options: [:])
try! handler.perform([request])
let obs = request.results ?? []
print("observations: \(obs.count)")
for o in obs.prefix(30) {
    let t = o.topCandidates(1).first?.string ?? "?"
    print("  [\(o.confidence)] \(t)")
}