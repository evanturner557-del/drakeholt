import * as THREE from 'three'
import stone from '../../static/tex/stone.png'
import flint from '../../static/tex/flint.png'
import turf_side from '../../static/tex/turf_side.png'
import turf_top from '../../static/tex/turf.png'
import soil from '../../static/tex/soil.png'
import trunk from '../../static/tex/trunk.png'
import trunk_end from '../../static/tex/trunk_end.png'
import canopy from '../../static/tex/canopy.png'
import sand from '../../static/tex/sand.png'
import boards from '../../static/tex/boards.png'
import crystal from '../../static/tex/crystal.png'
import chalk from '../../static/tex/chalk.png'
import glass from '../../static/tex/glass.png'
import foundation from '../../static/tex/foundation.png'

export enum MaterialType {
  grass = 'grass',
  dirt = 'dirt',
  tree = 'tree',
  leaf = 'leaf',
  sand = 'sand',
  stone = 'stone',
  flint = 'flint',
  wood = 'wood',
  crystal = 'crystal',
  chalk = 'chalk',
  glass = 'glass',
  foundation = 'foundation'
}

const loader = new THREE.TextureLoader()

const turfTopMaterial = loader.load(turf_top)
const turfSideMaterial = loader.load(turf_side)
const trunkMaterial = loader.load(trunk)
const trunkEndMaterial = loader.load(trunk_end)
const soilMaterial = loader.load(soil)
const stoneMaterial = loader.load(stone)
const flintMaterial = loader.load(flint)
const canopyMaterial = loader.load(canopy)
const sandMaterial = loader.load(sand)
const boardsMaterial = loader.load(boards)
const crystalMaterial = loader.load(crystal)
const chalkMaterial = loader.load(chalk)
const glassMaterial = loader.load(glass)
const foundationMaterial = loader.load(foundation)

// Soft filtering so 32px tiles read as painted ceramic, not crunchy default-pack pixels.
const all = [
  turfTopMaterial,
  turfSideMaterial,
  trunkMaterial,
  trunkEndMaterial,
  soilMaterial,
  stoneMaterial,
  flintMaterial,
  canopyMaterial,
  sandMaterial,
  boardsMaterial,
  crystalMaterial,
  chalkMaterial,
  glassMaterial,
  foundationMaterial
]
for (const tex of all) {
  tex.magFilter = THREE.LinearFilter
  tex.minFilter = THREE.LinearMipmapLinearFilter
  tex.generateMipmaps = true
}

export default class Materials {
  materials = {
    grass: [
      new THREE.MeshStandardMaterial({ map: turfSideMaterial }),
      new THREE.MeshStandardMaterial({ map: turfSideMaterial }),
      new THREE.MeshStandardMaterial({ map: turfTopMaterial }),
      new THREE.MeshStandardMaterial({ map: soilMaterial }),
      new THREE.MeshStandardMaterial({ map: turfSideMaterial }),
      new THREE.MeshStandardMaterial({ map: turfSideMaterial })
    ],
    dirt: new THREE.MeshStandardMaterial({ map: soilMaterial }),
    sand: new THREE.MeshStandardMaterial({ map: sandMaterial }),
    tree: [
      new THREE.MeshStandardMaterial({ map: trunkMaterial }),
      new THREE.MeshStandardMaterial({ map: trunkMaterial }),
      new THREE.MeshStandardMaterial({ map: trunkEndMaterial }),
      new THREE.MeshStandardMaterial({ map: trunkEndMaterial }),
      new THREE.MeshStandardMaterial({ map: trunkMaterial }),
      new THREE.MeshStandardMaterial({ map: trunkMaterial })
    ],
    leaf: new THREE.MeshStandardMaterial({
      map: canopyMaterial,
      transparent: true
    }),
    stone: new THREE.MeshStandardMaterial({ map: stoneMaterial }),
    flint: new THREE.MeshStandardMaterial({ map: flintMaterial }),
    wood: new THREE.MeshStandardMaterial({ map: boardsMaterial }),
    crystal: new THREE.MeshStandardMaterial({ map: crystalMaterial }),
    chalk: new THREE.MeshStandardMaterial({ map: chalkMaterial }),
    glass: new THREE.MeshStandardMaterial({
      map: glassMaterial,
      transparent: true
    }),
    foundation: new THREE.MeshStandardMaterial({ map: foundationMaterial })
  }

  get = (
    type: MaterialType
  ): THREE.MeshStandardMaterial | THREE.MeshStandardMaterial[] => {
    return this.materials[type]
  }
}
