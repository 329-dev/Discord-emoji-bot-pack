import AppKit
import Foundation
let input = URL(fileURLWithPath: CommandLine.arguments[1], isDirectory: true)
let output = URL(fileURLWithPath: CommandLine.arguments[2], isDirectory: true)
for file in try FileManager.default.contentsOfDirectory(at: input, includingPropertiesForKeys: nil) where file.pathExtension == "svg" {
    guard let image = NSImage(contentsOf: file),
          let bitmap = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: 512, pixelsHigh: 512,
              bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
              colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0) else {
        fatalError("Cannot render " + file.lastPathComponent)
    }
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: bitmap)
    let scale = min(512 / image.size.width, 512 / image.size.height)
    let w = image.size.width * scale
    let h = image.size.height * scale
    image.draw(in: NSRect(x: (512-w)/2, y: (512-h)/2, width: w, height: h))
    NSGraphicsContext.restoreGraphicsState()
    let destination = output.appendingPathComponent(file.deletingPathExtension().lastPathComponent + ".png")
    try bitmap.representation(using: .png, properties: [:])!.write(to: destination)
}
