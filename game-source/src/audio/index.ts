// Drakeholt sound: every effect is synthesised live with the Web Audio API (no recorded or third-party audio).
import * as THREE from 'three'
import { BlockType } from '../terrain'
import { isMobile } from '../utils'

// filter centre (Hz) and length (s) per block type, in BlockType order
const VOICE: [number, number][] = [
  [900, 0.09], // grass
  [2400, 0.08], // sand
  [380, 0.12], // tree
  [1600, 0.07], // leaf
  [520, 0.1], // dirt
  [1300, 0.07], // stone
  [1200, 0.07], // coal
  [450, 0.1], // wood
  [3200, 0.12], // crystal
  [1800, 0.08], // chalk
  [4200, 0.14] // glass
]

export default class Audio {
  constructor(_camera: THREE.PerspectiveCamera) {
    const start = () => {
      if (!this.ctx) {
        const AC = window.AudioContext || (window as any).webkitAudioContext
        if (AC) this.ctx = new AC()
      }
      if (this.ctx && this.ctx.state === 'suspended') this.ctx.resume()
    }
    document.addEventListener('pointerdown', start, { passive: true })
    document.addEventListener('keydown', start)
  }

  ctx: AudioContext | null = null
  disabled = false

  playSound(type: BlockType) {
    if (this.disabled || !this.ctx || isMobile) return
    const [freq, len] = VOICE[type] || [1000, 0.08]
    const ctx = this.ctx
    const n = Math.floor(ctx.sampleRate * len)
    const buf = ctx.createBuffer(1, n, ctx.sampleRate)
    const d = buf.getChannelData(0)
    for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, 3)
    const src = ctx.createBufferSource()
    src.buffer = buf
    const f = ctx.createBiquadFilter()
    f.type = 'bandpass'
    f.frequency.value = freq * (0.9 + Math.random() * 0.2)
    f.Q.value = 1.2
    const g = ctx.createGain()
    g.gain.value = 0.35
    src.connect(f).connect(g).connect(ctx.destination)
    src.start()
  }
}
