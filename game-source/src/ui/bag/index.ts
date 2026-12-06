import turf from '../../static/icon/turf.png'
import stone from '../../static/icon/stone.png'
import trunk from '../../static/icon/trunk.png'
import boards from '../../static/icon/boards.png'
import crystal from '../../static/icon/crystal.png'
import chalk from '../../static/icon/chalk.png'
import glass from '../../static/icon/glass.png'
import { isMobile } from '../../utils'

export default class Bag {
  constructor() {
    if (isMobile) return

    this.bag.className = 'bag'
    this.bag.setAttribute('aria-label', 'Materials')
    this.items[0].classList.add('selected')

    const label = document.createElement('div')
    label.className = 'bag-label'
    label.textContent = 'Materials'
    this.bag.appendChild(label)

    for (let i = 0; i < this.items.length; i++) {
      this.bag.appendChild(this.items[i])
    }
    document.body.appendChild(this.bag)

    document.body.addEventListener('keydown', (e: KeyboardEvent) => {
      const n = parseInt(e.key)
      if (isNaN(n) || n < 1 || n > this.items.length) {
        return
      }

      for (let i = 0; i < this.items.length; i++) {
        this.items[i].classList.remove('selected')
      }

      this.current = n - 1
      this.items[this.current].classList.add('selected')
    })

    document.body.addEventListener('wheel', (e: WheelEvent) => {
      if (!this.wheelGap) {
        this.wheelGap = true
        setTimeout(() => {
          this.wheelGap = false
        }, 100)
        const last = this.items.length - 1
        if (e.deltaY > 0) {
          this.current++
          this.current > last && (this.current = 0)
        } else if (e.deltaY < 0) {
          this.current--
          this.current < 0 && (this.current = last)
        }
        for (let i = 0; i < this.items.length; i++) {
          this.items[i].classList.remove('selected')
        }
        this.items[this.current].classList.add('selected')
      }
    })
  }
  wheelGap = false
  current = 0
  icon = [turf, stone, trunk, boards, crystal, chalk, glass]
  iconIndex = 0
  y = 0

  bag = document.createElement('div')

  items = new Array(7).fill(null).map(() => {
    let item = document.createElement('div')
    item.className = 'item'

    let img = document.createElement('img')
    if (this.icon[this.iconIndex]) {
      img.className = 'icon'
      img.alt = 'material'
      img.src = this.icon[this.iconIndex++]
      item.appendChild(img)
    }

    return item
  })
}
