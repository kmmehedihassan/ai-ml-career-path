// A short shower of paper and leaves. Skipped for people who prefer less motion.
export function confetti() {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return
  const canvas = document.createElement('canvas')
  canvas.className = 'confetti'
  canvas.setAttribute('aria-hidden', 'true')
  document.body.append(canvas)
  const pen = canvas.getContext('2d')
  const [w, h] = [canvas.width = innerWidth, canvas.height = innerHeight]
  const colours = ['#ffe35a', '#3059cf', '#d6334a', '#3f9c5a', '#f2a024']
  const bits = Array.from({ length: 110 }, () => ({
    x: w / 2 + (Math.random() - 0.5) * w * 0.3, y: h * 0.45, vx: (Math.random() - 0.5) * 15, vy: -6 - Math.random() * 11,
    size: 5 + Math.random() * 7, spin: Math.random() * 6, turn: (Math.random() - 0.5) * 0.3, leaf: Math.random() < 0.35,
    colour: colours[Math.floor(Math.random() * colours.length)],
  }))
  const start = performance.now()
  requestAnimationFrame(function frame(now) {
    const age = now - start
    pen.clearRect(0, 0, w, h)
    pen.globalAlpha = Math.max(0, Math.min(1, (2400 - age) / 600))
    for (const b of bits) {
      b.vy += 0.32; b.vx *= 0.985; b.x += b.vx; b.y += b.vy; b.spin += b.turn
      pen.save(); pen.translate(b.x, b.y); pen.rotate(b.spin); pen.fillStyle = b.leaf ? '#3f9c5a' : b.colour
      if (b.leaf) { pen.beginPath(); pen.ellipse(0, 0, b.size, b.size / 2.4, 0, 0, 7); pen.fill() } else pen.fillRect(-b.size / 2, -b.size / 3, b.size, b.size / 1.5)
      pen.restore()
    }
    age < 2400 ? requestAnimationFrame(frame) : canvas.remove()
  })
}
