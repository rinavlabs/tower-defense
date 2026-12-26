#############################################
# 1. Imports
#############################################
from cmu_graphics import *
import random
import math

#############################################
# 2. Tower types (the shop)
#############################################
towerTypes = {
    'trooper': {'name': 'Clone Trooper', 'cost': 100, 'range': 120,
                'damage': 1, 'cooldown': 15, 'color': 'white', 'attack':'shot'},
    'jedi': {'name': 'Jedi Knight', 'cost': 175, 'range': 80,
                'damage': 2, 'cooldown': 20, 'color': 'white', 'attack':'area'},
    'atat': {'name': 'AT-AT walker', 'cost': 250, 'range': 180,
                'damage': 5, 'cooldown': 40, 'color': 'white', 'attack':'shot'},
    'forceSlow': {'name': 'Force Slow', 'cost': 150, 'range': 100,
                'damage': 0, 'cooldown': 30, 'color': 'white', 'attack':'slow'},
    'starfighter': {'name': 'Jedi Starfighter', 'cost': 450, 'range': 200,
                'damage': 4, 'cooldown': 8, 'color': 'white', 'attack':'shot'},
}

#############################################
# 2b. Droid types (the enemies)
# hp and speed are base values at wave 0; spawnDroid scales them up
# with the wave number. 'shield' = hits blocked before hp takes damage.
# 'size' = half-width in pixels (used for drawing and the health bar).
#############################################
droidTypes = {
    'battle':      {'name': 'Battle Droid', 'hp': 3, 'speed': 2.0,
                    'livesLost': 1, 'reward': 5, 'color': 'silver',
                    'shield': 0, 'size': 12},
    'droideka':    {'name': 'Droideka', 'hp': 6, 'speed': 3.0,
                    'livesLost': 1, 'reward': 10, 'color': 'peru',
                    'shield': 3, 'size': 12},
    'magnaguard':  {'name': 'MagnaGuard', 'hp': 15, 'speed': 1.2,
                    'livesLost': 2, 'reward': 15, 'color': 'darkSlateGray',
                    'shield': 0, 'size': 14},
    'dreadnought': {'name': 'Separatist Dreadnought', 'hp': 150, 'speed': 0.6,
                    'livesLost': 10, 'reward': 200, 'color': 'slateGray',
                    'shield': 0, 'size': 40},
}

PATH_WIDTH = 28      # thickness of the drawn path in pixels
TOWER_RADIUS = 16    # size of a placed tower
MAX_WAVES = 20       # survive this many waves to win

#############################################
# 3. onAppStart
#############################################
def onAppStart(app):
    app.width = 800
    app.height = 800
    app.stepsPerSecond = 20

    # Starfield for the title screen.
    app.stars = []
    for i in range(120):
        x = random.randrange(0, 800)
        y = random.randrange(0, 800)
        r = random.choice([1, 1, 1, 2])
        app.stars.append((x, y, r))

    # The playable map area is 600 wide (x: 0-600) by 800 tall (y: 0-800).
    # The gray HUD bar occupies x: 600-800.
    #
    # Each map has:
    #   'path'        - ordered list of (x, y) waypoints the droids walk along
    #   'bgColor'     - background fill for the map area
    #   'pathColor'   - color of the walkable path line
    #   'decorations' - themed shapes:
    #                     {'kind': 'circle', 'x','y','r','fill','border'}
    #                     {'kind': 'rect',   'x','y','w','h','fill','border'}
    app.maps = {
        'Tatooine': {
            'bgColor': 'tan',
            'pathColor': 'saddleBrown',
            'path': [
                (0, 300), (130, 330),
                (240, 380), (240, 520), (130, 560),
                (250, 680), (400, 600),
                (510, 430), (390, 320), (450, 200),
                (580, 200), (600, 200),
            ],
            'decorations': [
                {'kind': 'circle', 'x': 130, 'y': 440, 'r': 70,
                 'fill': 'burlyWood', 'border': 'saddleBrown'},
                {'kind': 'circle', 'x': 130, 'y': 440, 'r': 35,
                 'fill': 'tan', 'border': 'saddleBrown'},
                {'kind': 'circle', 'x': 510, 'y': 310, 'r': 65,
                 'fill': 'burlyWood', 'border': 'saddleBrown'},
                {'kind': 'circle', 'x': 510, 'y': 310, 'r': 32,
                 'fill': 'tan', 'border': 'saddleBrown'},
                {'kind': 'circle', 'x': 300, 'y': 120, 'r': 18, 'fill': 'rosyBrown'},
                {'kind': 'circle', 'x': 60, 'y': 650, 'r': 22, 'fill': 'rosyBrown'},
                {'kind': 'circle', 'x': 350, 'y': 680, 'r': 16, 'fill': 'rosyBrown'},
            ],
        },
        'Coruscant': {
            'bgColor': 'slateGray',
            'pathColor': 'gold',
            'path': [
                (0, 80), (120, 80), (120, 200), (240, 200),
                (240, 80), (360, 80), (360, 220), (480, 220),
                (480, 100), (560, 160), (520, 300), (400, 320),
                (300, 320), (260, 420), (360, 460), (480, 460),
                (520, 560), (420, 600), (300, 600), (300, 700),
                (200, 720), (120, 660), (160, 560), (120, 480),
                (40, 520), (40, 640), (120, 740), (300, 760),
                (480, 760), (600, 740),
            ],
            'decorations': [
                {'kind': 'rect', 'x': 10, 'y': 110, 'w': 90, 'h': 70,
                 'fill': 'dimGray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 150, 'y': 230, 'w': 70, 'h': 90,
                 'fill': 'gray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 390, 'y': 110, 'w': 70, 'h': 80,
                 'fill': 'dimGray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 350, 'y': 350, 'w': 100, 'h': 70,
                 'fill': 'gray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 420, 'y': 630, 'w': 90, 'h': 90,
                 'fill': 'dimGray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 180, 'y': 620, 'w': 60, 'h': 60,
                 'fill': 'gray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 60, 'y': 300, 'w': 80, 'h': 120,
                 'fill': 'dimGray', 'border': 'lightGray'},
                {'kind': 'rect', 'x': 500, 'y': 330, 'w': 70, 'h': 90,
                 'fill': 'gray', 'border': 'lightGray'},
            ],
        },
        'Geonosis': {
            'bgColor': 'chocolate',
            'pathColor': 'sandyBrown',
            'path': [
                (0, 640), (200, 600), (427, 527),
                (480, 400), (427, 273), (300, 220),
                (173, 273), (120, 400), (173, 527),
                (300, 700), (430, 650), (600, 600),
            ],
            'decorations': [
                {'kind': 'circle', 'x': 300, 'y': 400, 'r': 55,
                 'fill': 'sienna', 'border': 'black'},
                {'kind': 'circle', 'x': 60, 'y': 120, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 300, 'y': 50, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 540, 'y': 120, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 580, 'y': 400, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 540, 'y': 690, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 300, 'y': 760, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 60, 'y': 690, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
                {'kind': 'circle', 'x': 40, 'y': 400, 'r': 26, 'fill': 'dimGray', 'border': 'black'},
            ],
        },
        'Naboo': {
            'bgColor': 'forestGreen',
            'pathColor': 'peru',
            'path': [
                (0, 100), (140, 130), (240, 90), (330, 150),
                (300, 260), (170, 290), (120, 390), (220, 450),
                (360, 420), (470, 470), (460, 580), (330, 620),
                (200, 600), (110, 660), (160, 740), (320, 760),
                (470, 720), (560, 760), (600, 740),
            ],
            'decorations': [
                {'kind': 'circle', 'x': 470, 'y': 230, 'r': 90, 'fill': 'steelBlue'},
                {'kind': 'circle', 'x': 400, 'y': 300, 'r': 55, 'fill': 'steelBlue'},
                {'kind': 'circle', 'x': 70, 'y': 230, 'r': 24, 'fill': 'darkGreen'},
                {'kind': 'circle', 'x': 40, 'y': 480, 'r': 28, 'fill': 'darkGreen'},
                {'kind': 'circle', 'x': 250, 'y': 540, 'r': 22, 'fill': 'darkGreen'},
                {'kind': 'circle', 'x': 540, 'y': 390, 'r': 26, 'fill': 'darkGreen'},
                {'kind': 'circle', 'x': 300, 'y': 680, 'r': 20, 'fill': 'darkGreen'},
                {'kind': 'circle', 'x': 150, 'y': 500, 'r': 18, 'fill': 'green'},
                {'kind': 'circle', 'x': 520, 'y': 630, 'r': 20, 'fill': 'green'},
                {'kind': 'circle', 'x': 90, 'y': 60, 'r': 18, 'fill': 'green'},
            ],
        },
    }
    app.mapNames = list(app.maps)
    app.selectedMap = None

    # Everything left of barLeft is the map; right of it is the HUD panel.
    app.barLeft = 600

    app.mode = 'start'   # 'start' -> 'map' -> 'game' -> 'gameOver'
    resetGame(app)

#############################################
# 4. onMousePress
#############################################
def onMousePress(app, mouseX, mouseY):
    if app.mode == 'start':
        if hitStartButton(app, mouseX, mouseY):
            app.mode = 'map'
            app.message = 'Please select a map to play'
        return

    if app.mode == 'map':
        if inRect(mouseX, mouseY, backButton()):
            app.mode = 'start'
            return
        for i in range(len(app.mapNames)):
            if inRect(mouseX, mouseY, mapButton(i)):
                resetGame(app)
                app.selectedMap = app.mapNames[i]
                app.path = app.maps[app.selectedMap]['path']
                app.mode = 'game'
                app.message = 'Place troopers, then Start Wave'
        return

    if app.mode == 'gameOver':
        # Any click goes back to the title screen.
        resetGame(app)
        app.selectedMap = None
        app.mode = 'start'
        return

    if app.mode == 'game':
        if inRect(mouseX, mouseY, quitButton(app)):
            resetGame(app)
            app.selectedMap = None
            app.mode = 'start'
            return
        if inRect(mouseX, mouseY, waveButton(app)):
            startWave(app)
            return
        names = list(towerTypes)
        for i in range(len(names)):
            if inRect(mouseX, mouseY, shopButton(app, i)):
                app.selectedType = names[i]
                app.message = 'Selected ' + towerTypes[names[i]]['name']
                return
        if mouseX < app.barLeft:
            # Clicking an existing tower upgrades it; otherwise build.
            tower = towerAt(app, mouseX, mouseY)
            if tower is not None:
                upgradeTower(app, tower)
            else:
                tryPlaceTower(app, mouseX, mouseY)

#############################################
# 5. onKeyPress
#############################################
def onKeyPress(app, key):
    if app.mode != 'game':
        return
    if key == 'space':
        startWave(app)
    names = list(towerTypes)
    if key.isdigit() and 1<=int(key)<=len(names):
        app.selectedType = names[int(key)-1]
        app.message = 'Selected '+ towerTypes[app.selectedType]['name']

#############################################
# 6. onStep (the game loop, runs 20x per second)
#############################################
def onStep(app):
    if app.mode != 'game' or not app.waveActive:
        return

    # Spawn the next droid in the queue, spaced out by spawnDelay steps.
    if len(app.spawnQueue) > 0:
        app.spawnTimer += 1
        if app.spawnTimer >= app.spawnDelay:
            spawnDroid(app, app.spawnQueue.pop(0))
            app.spawnTimer = 0

    # Move droids. Any that reach the exit cost that type's livesLost.
    for droid in app.droids[:]:
        if moveDroid(app, droid):
            app.droids.remove(droid)
            app.lives -= droid['livesLost']
            if app.lives <= 0:
                app.lives = 0
                app.won = False
                app.mode = 'gameOver'
                return

    updateTowers(app)
    updateShots(app)

    # Wave cleared: queue is empty and nothing alive.
    if len(app.spawnQueue) == 0 and len(app.droids) == 0:
        app.waveActive = False
        app.shots = []
        app.coins += 100
        if app.waveNumber >= MAX_WAVES:
            app.won = True
            app.mode = 'gameOver'
        else:
            app.message = f'Wave {app.waveNumber} cleared! +100 coins'

#############################################
# 7. Button rectangles: (left, top, width, height)
#############################################
def inRect(x, y, rect):
    left, top, w, h = rect
    return left <= x <= left + w and top <= y <= top + h

def backButton():
    return (20, 720, 120, 50)

def quitButton(app):
    return (app.barLeft + 20, app.height - 70, app.width - app.barLeft - 40, 50)

def waveButton(app):
    return (app.barLeft + 20, app.height - 140, app.width - app.barLeft - 40, 50)

def shopButton(app, i):
    # i-th tower in the shop list, stacked under the 'Shop' header.
    return (app.barLeft + 20, 230 + i * 75, app.width - app.barLeft - 40, 65)

#############################################
# 8. resetGame
#############################################
def resetGame(app):
    app.coins = 250
    app.lives = 20
    app.waveNumber = 0
    app.path = []             # set when a map is chosen

    app.droids = []
    app.spawnQueue = []       # droid type names still to spawn this wave
    app.spawnTimer = 0
    app.spawnDelay = 25

    app.towers = []
    app.shots = []
    app.selectedType = 'trooper'

    app.waveActive = False
    app.won = False
    app.message = ''

#############################################
# 9. startWave
#############################################
def startWave(app):
    if app.waveActive:
        app.message = 'Wave already in progress'
        return
    app.waveNumber += 1
    app.waveActive = True
    w = app.waveNumber

    # Build the list of droid type names for this wave.
    if w <= 3:          # battle droids only
        queue = ['battle'] * (5 + 2 * w)
    elif w <= 7:        # add droidekas
        queue = ['battle'] * (5 + w) + ['droideka'] * (w - 3)
    elif w <= 14:       # add MagnaGuards
        queue = (['battle'] * (6 + w) + ['droideka'] * (w - 4) +
                 ['magnaguard'] * (w - 7))
    else:               # all three, ramping up faster
        queue = (['battle'] * (8 + w) + ['droideka'] * (w - 3) +
                 ['magnaguard'] * (w - 6))
    random.shuffle(queue)            # mix the types together
    if w >= 18:
        queue.append('dreadnought')  # boss always comes last

    app.spawnQueue = queue
    app.spawnTimer = app.spawnDelay  # first droid spawns right away
    app.message = f'Wave {app.waveNumber} incoming!'

#############################################
# 10. Droids: spawning and movement along the pixel path
#############################################
def spawnDroid(app, typeName):
    info = droidTypes[typeName]
    startX, startY = app.path[0]
    w = app.waveNumber
    # Scale base stats by wave. For a battle droid this gives exactly the
    # old numbers (hp = 3 + wave, speed = 2 + 0.15*wave); other types keep
    # the same proportions relative to it.
    hp = rounded(info['hp'] * (1 + w / 3))
    droid = {
        'type': typeName,
        'x': startX,
        'y': startY,
        'pathIndex': 1,                    # heading toward waypoint 1
        'speed': info['speed'] * (1 + w * 0.075),
        'slowTimer': 0,
        'hp': hp,
        'maxHP': hp,
        'shield': info['shield'],          # hits left before hp is touched
        'livesLost': info['livesLost'],
        'reward': info['reward'],
    }
    app.droids.append(droid)

def damageDroid(app, droid, damage):
    # Every hit (shot or Jedi area pulse) goes through here.
    # An active shield absorbs the whole hit and loses one charge.
    if droid['shield'] > 0:
        droid['shield'] -= 1
        return
    droid['hp'] -= damage
    if droid['hp'] <= 0 and droid in app.droids:
        app.droids.remove(droid)
        app.coins += droid['reward']

def moveDroid(app, droid):
    # Moves the droid toward its next waypoint.
    # Returns True if the droid walked off the end of the path.
    if droid['slowTimer']>0:
        droid['slowTimer']-=1
        stepLeft = droid['speed']*0.5
    else:
        stepLeft = droid['speed']
    # Loop so a fast droid can pass through a corner in one step.
    while stepLeft > 0:
        if droid['pathIndex'] >= len(app.path):
            return True
        targetX, targetY = app.path[droid['pathIndex']]
        dx = targetX - droid['x']
        dy = targetY - droid['y']
        dist = (dx**2 + dy**2) ** 0.5
        if dist <= stepLeft:
            droid['x'], droid['y'] = targetX, targetY
            droid['pathIndex'] += 1
            stepLeft -= dist
        else:
            droid['x'] += dx / dist * stepLeft
            droid['y'] += dy / dist * stepLeft
            stepLeft = 0
    return droid['pathIndex'] >= len(app.path)

#############################################
# 11. Geometry helpers for placement rules
#############################################
def distToSegment(px, py, x1, y1, x2, y2):
    # Shortest distance from point (px, py) to the segment (x1,y1)-(x2,y2).
    dx = x2 - x1
    dy = y2 - y1
    lengthSq = dx**2 + dy**2
    if lengthSq == 0:
        return ((px - x1)**2 + (py - y1)**2) ** 0.5
    # t is how far along the segment the closest point is (0 to 1).
    t = ((px - x1) * dx + (py - y1) * dy) / lengthSq
    t = max(0, min(1, t))
    closestX = x1 + t * dx
    closestY = y1 + t * dy
    return ((px - closestX)**2 + (py - closestY)**2) ** 0.5

def tooCloseToPath(app, x, y):
    # A tower overlaps the road if its edge touches the path's edge.
    limit = PATH_WIDTH / 2 + TOWER_RADIUS
    for i in range(len(app.path) - 1):
        x1, y1 = app.path[i]
        x2, y2 = app.path[i + 1]
        if distToSegment(x, y, x1, y1, x2, y2) < limit:
            return True
    return False

#############################################
# 12. tryPlaceTower
#############################################
def tryPlaceTower(app, x, y):
    info = towerTypes[app.selectedType]

    if app.selectedType == 'starfighter':
        # The starfighter flies, so it may sit over the road. Its whole
        # orbit circle (orbit radius + ship size) must stay on the map.
        reach = 150 + 22          # orbit radius + half the ship's size
        if (x < reach or x > app.barLeft - reach or
            y < reach or y > app.height - reach):
            app.message = 'Orbit would leave the map'
            return
    else:
        # Keep the whole tower on the map.
        if (x < TOWER_RADIUS or x > app.barLeft - TOWER_RADIUS or
            y < TOWER_RADIUS or y > app.height - TOWER_RADIUS):
            app.message = 'Too close to the edge'
            return
        if tooCloseToPath(app, x, y):
            app.message = "Can't build on the road!"
            return
    for tower in app.towers:
        dist = ((tower['x'] - x)**2 + (tower['y'] - y)**2) ** 0.5
        if dist < TOWER_RADIUS * 2:
            app.message = 'Too close to another tower'
            return
    if app.coins < info['cost']:
        app.message = f"Need {info['cost']} coins for {info['name']}"
        return

    app.coins -= info['cost']
    tower = {
        'type': app.selectedType,
        'x': x,
        'y': y,
        'range': info['range'],
        'damage': info['damage'],
        'cooldown': info['cooldown'],
        'timer': 0,               # steps until it can shoot again
        'level': 0,               # number of upgrades bought (max 3)
    }
    if app.selectedType == 'starfighter':
        # Orbit data. (cx, cy) is the fixed center where the player
        # clicked; (x, y) becomes the ship's moving position on the circle.
        tower['cx'] = x
        tower['cy'] = y
        tower['orbit'] = 150      # orbit radius in pixels
        tower['angle'] = 0        # current angle around the circle (radians)
        tower['x'] = x + tower['orbit']   # start at angle 0 (right side)
    app.towers.append(tower)
    app.message = f"{info['name']} deployed (click it to upgrade: {int(info['cost']*0.75)} coins)"

#############################################
# 12b. Upgrades
#############################################
MAX_LEVEL = 3

def towerAt(app, x, y):
    # The tower under the mouse, or None. A starfighter can be clicked
    # either on the ship itself or on its orbit center.
    for tower in app.towers:
        spots = [(tower['x'], tower['y'])]
        if tower['type'] == 'starfighter':
            spots.append((tower['cx'], tower['cy']))
        for (tx, ty) in spots:
            if ((tx - x)**2 + (ty - y)**2) ** 0.5 <= TOWER_RADIUS + 4:
                return tower
    return None

def upgradeCost(tower):
    return int(towerTypes[tower['type']]['cost'] * 0.75)

def upgradeTower(app, tower):
    info = towerTypes[tower['type']]
    if tower['level'] >= MAX_LEVEL:
        app.message = f"{info['name']} is fully upgraded"
        return
    cost = upgradeCost(tower)
    if app.coins < cost:
        app.message = f"Upgrade needs {cost} coins"
        return
    app.coins -= cost
    tower['level'] += 1
    lvl = tower['level']
    # Each level adds to the BASE stats so upgrades don't compound:
    #   +50% damage, +20% range, -10% cooldown (never below 1 step).
    tower['damage'] = info['damage'] * (1 + 0.5 * lvl)
    tower['range'] = info['range'] * (1 + 0.2 * lvl)
    tower['cooldown'] = max(1, rounded(info['cooldown'] * (1 - 0.1 * lvl)))
    app.message = f"{info['name']} upgraded to level {lvl}"

#############################################
# 13. Towers shooting and projectiles
#############################################
def updateTowers(app):
    for tower in app.towers:
        info = towerTypes[tower['type']]
        if tower['type'] == 'starfighter':
            # Fly around the orbit circle every step, even while the
            # weapon is cooling down. Advance the angle a little, then use
            # cos/sin to turn that angle into a point on the circle:
            #   x = cx + r*cos(angle),  y = cy + r*sin(angle)
            # 0.08 radians per step is one full lap (2*pi) in ~78 steps,
            # about 4 seconds at 20 steps per second.
            tower['angle'] = (tower['angle'] + 0.08) % (2 * math.pi)
            tower['x'] = tower['cx'] + tower['orbit'] * math.cos(tower['angle'])
            tower['y'] = tower['cy'] + tower['orbit'] * math.sin(tower['angle'])
        if tower['timer'] > 0:
            tower['timer'] -= 1
            continue
        if info['attack']=='shot':
            target = findTarget(app, tower)
            if target is not None:
                fireShot(app, tower, target)
                tower['timer'] = tower['cooldown']
        elif info['attack']=='area':
            hitAny = False
            for droid in app.droids[:]:
                dist = ((droid['x']-tower['x'])**2+(droid['y']-tower['y'])**2)**0.5
                if dist <= tower['range']:
                    damageDroid(app, droid, tower['damage'])
                    hitAny = True
            if hitAny==True:
                tower['timer']= tower['cooldown']
        elif info['attack']=='slow':
            for droid in app.droids:
                dist = ((droid['x']-tower['x'])**2+(droid['y']-tower['y'])**2)**0.5
                if dist <= tower['range']:
                    droid['slowTimer'] = 50
            tower['timer'] = tower['cooldown']

        

def findTarget(app, tower):
    # Closest droid within the tower's range, or None.
    closest = None
    closestDist = tower['range']
    for droid in app.droids:
        dist = ((droid['x'] - tower['x'])**2 + (droid['y'] - tower['y'])**2) ** 0.5
        if dist <= closestDist:
            closest = droid
            closestDist = dist
    return closest

def fireShot(app, tower, target):
    app.shots.append({
        'x': tower['x'],
        'y': tower['y'],
        'target': target,          # shots home in on this droid
        'damage': tower['damage'],
        'speed': 12,
    })

def updateShots(app):
    for shot in app.shots[:]:
        target = shot['target']
        # Target already destroyed or escaped: drop the shot.
        if target not in app.droids:
            app.shots.remove(shot)
            continue
        dx = target['x'] - shot['x']
        dy = target['y'] - shot['y']
        dist = (dx**2 + dy**2) ** 0.5
        if dist <= shot['speed']:
            # Hit!
            app.shots.remove(shot)
            damageDroid(app, target, shot['damage'])
        else:
            shot['x'] += dx / dist * shot['speed']
            shot['y'] += dy / dist * shot['speed']

#############################################
# 14. Title / map-select buttons
#############################################
def hitStartButton(app, mouseX, mouseY):
    return 300 <= mouseX <= 500 and 400 <= mouseY <= 470

def mapButton(i):
    return (250, 180 + i * 110, 300, 80)

#############################################
# 15. Drawing
#############################################
def redrawAll(app):
    if app.mode == 'start':
        drawStartScreen(app)
    elif app.mode == 'map':
        drawMapSelect(app)
    elif app.mode == 'game':
        drawGame(app)
    elif app.mode == 'gameOver':
        drawGame(app)
        drawGameOver(app)

def drawStartScreen(app):
    drawRect(0, 0, app.width, app.height, fill='black')
    for (x, y, r) in app.stars:
        drawCircle(x, y, r, fill='white')
    drawLabel('STAR WARS', 400, 160, size=70, fill='gold', bold=True)
    drawLabel('Clone Wars Defense', 400, 250, size=48, fill='gold', bold=True)
    drawRect(300, 400, 200, 70, fill='gold')
    drawLabel('Start', 400, 435, size=28)

def drawMapSelect(app):
    drawRect(0, 0, app.width, app.height, fill='black')
    drawLabel(app.message, 400, 100, size=28, fill='white')
    for i in range(len(app.mapNames)):
        name = app.mapNames[i]
        left, top, w, h = mapButton(i)
        drawRect(left, top, w, h, fill=app.maps[name]['bgColor'])
        drawLabel(name, left + w/2, top + h/2, size=24)
    left, top, w, h = backButton()
    drawRect(left, top, w, h, fill='gold')
    drawLabel('Back', left + w/2, top + h/2, size=22)

def drawDecorations(mapData):
    for d in mapData['decorations']:
        border = d.get('border', None)
        if d['kind'] == 'circle':
            drawCircle(d['x'], d['y'], d['r'], fill=d['fill'], border=border)
        elif d['kind'] == 'rect':
            drawRect(d['x'], d['y'], d['w'], d['h'], fill=d['fill'], border=border)

def drawPath(mapData):
    # A circle at each waypoint rounds the corners so the path looks
    # like one continuous road.
    path = mapData['path']
    color = mapData['pathColor']
    for (x, y) in path:
        drawCircle(x, y, PATH_WIDTH / 2, fill=color)
    for i in range(len(path) - 1):
        x1, y1 = path[i]
        x2, y2 = path[i + 1]
        drawLine(x1, y1, x2, y2, fill=color, lineWidth=PATH_WIDTH)

def drawTowers(app):
    for tower in app.towers:
        info = towerTypes[tower['type']]
        x, y = tower['x'], tower['y']
        if tower['type']=='trooper':
            drawCircle(tower['x'], tower['y'], TOWER_RADIUS, fill=info['color'],
                    border='gray', borderWidth=2)
            drawCircle(tower['x'], tower['y'] - 4, 6, fill='lightBlue')
        
        elif tower['type']=='jedi':
            drawRect(x, y+4, 16,24, fill='saddleBrown', align='center')
            drawRect(x, y-6, 10, 8, fill= 'wheat', align='center')
            drawRect(x+11, y-2, 3, 22, fill='deepSkyBlue', align='center')

        elif tower['type']=='atat':
            # Scaled ~1.75x so it reads as a big walker next to a trooper.
            drawRect(x, y-10, 56, 28, fill='gray', border = 'dimGray',align='center')
            drawRect(x+35, y-7, 18, 14, fill='gray', border = 'dimGray',align='center')
            for legX in [x-21, x-9, x+9, x+21]:
                drawRect(legX, y+14, 5, 24, fill='dimGray', align='center')
        elif tower['type']=='forceSlow':
            drawCircle(x, y, tower['range'], fill=None, border = 'mediumPurple', opacity=30)
            drawRect(x, y, 16, 16, fill='mediumPurple',border='indigo', rotateAngle=45, align='center')
            drawCircle(x, y, 4, fill='lavender')
        elif tower['type']=='starfighter':
            drawCircle(tower['cx'], tower['cy'], tower['orbit'], fill = None, border = 'white', opacity = 20, dashes = True)
            heading = math.degrees(tower['angle'])+180
            # Scaled ~1.6x so the ship is larger than a trooper.
            drawPolygon(x, y-22, x-16, y+16, x+16, y+16, fill='lightGray',border = 'dimGray', rotateAngle=heading)
            drawCircle(x,y,6, fill='orangeRed')
        # Upgrade indicator: one gold ring per level, plus pips underneath.
        for i in range(tower['level']):
            drawCircle(x, y, 24 + i * 5, fill=None, border='gold',
                       borderWidth=2, opacity=80)
            drawCircle(x - 8 + i * 8, y + 30, 3, fill='gold')

def rotatedPoint(x, y, dist, angle):
    # Point 'dist' pixels from (x, y) in direction 'angle' (radians).
    return (x + dist * math.cos(angle), y + dist * math.sin(angle))

def drawDroids(app):
    for droid in app.droids:
        info = droidTypes[droid['type']]
        x, y, s = droid['x'], droid['y'], info['size']
        if droid['type'] == 'battle':
            drawRect(x - 12, y - 12, 24, 24, fill='silver',
                     border='dimGray', borderWidth=2)
            drawCircle(x, y - 2, 4, fill='red')
        elif droid['type'] == 'droideka':
            if droid['shield'] > 0:
                # Blue bubble; fades a bit as charges are used up.
                drawCircle(x, y, s + 7, fill='deepSkyBlue',
                           opacity=15 + 10 * droid['shield'],
                           border='cyan', borderWidth=2)
            drawCircle(x, y, s, fill=info['color'], border='saddleBrown',
                       borderWidth=2)
            drawCircle(x, y - 2, 4, fill='red')
        elif droid['type'] == 'magnaguard':
            drawCircle(x, y, s + 5, fill='purple', opacity=30)   # aura
            drawRect(x - s, y - s, 2 * s, 2 * s, fill=info['color'],
                     border='mediumPurple', borderWidth=3)
            drawCircle(x - 5, y - 3, 3, fill='red')
            drawCircle(x + 5, y - 3, 3, fill='red')
        elif droid['type'] == 'dreadnought':
            # Point toward the waypoint it is heading to.
            i = min(droid['pathIndex'], len(app.path) - 1)
            tx, ty = app.path[i]
            angle = math.atan2(ty - y, tx - x)
            back = angle + math.pi
            # Two wing triangles near the back, angled outward.
            for side in [1, -1]:
                wx, wy = rotatedPoint(x, y, s * 0.6, back + side * 0.9)
                p1 = rotatedPoint(wx, wy, 14, angle)
                p2 = rotatedPoint(wx, wy, 18, back + side * 0.6)
                p3 = rotatedPoint(wx, wy, 14, back)
                drawPolygon(*p1, *p2, *p3, fill='dimGray', border='black')
            # Main hull: long triangle, nose forward.
            nose = rotatedPoint(x, y, s, angle)
            left = rotatedPoint(x, y, s * 0.8, back + 0.55)
            right = rotatedPoint(x, y, s * 0.8, back - 0.55)
            drawPolygon(*nose, *left, *right, fill=info['color'],
                        border='black', borderWidth=2)
            drawCircle(x, y, 5, fill='red')
        # Health bar above the droid, sized to the droid.
        barW = 2 * s
        frac = max(0, droid['hp'] / droid['maxHP'])
        drawRect(x - s, y - s - 10, barW, 4, fill='red')
        if frac > 0:
            drawRect(x - s, y - s - 10, barW * frac, 4, fill='lime')

def drawShots(app):
    for shot in app.shots:
        drawCircle(shot['x'], shot['y'], 3, fill='deepSkyBlue')

def drawPanel(app):
    drawRect(app.barLeft, 0, app.width - app.barLeft, app.height, fill='gray')
    cx = app.barLeft + (app.width - app.barLeft) / 2
    drawLabel(app.selectedMap, cx, 40, size=22, fill='white', bold=True)
    drawLabel(f'Coins: {app.coins}', cx, 90, size=18, fill='white')
    drawLabel(f'Lives: {app.lives}', cx, 120, size=18, fill='white')
    drawLabel(f'Wave: {app.waveNumber} / {MAX_WAVES}', cx, 150, size=18, fill='white')

    # Shop
    drawLabel('Shop', cx, 205, size=20, fill='gold', bold=True)
    names = list(towerTypes)
    for i in range(len(names)):
        info = towerTypes[names[i]]
        left, top, w, h = shopButton(app, i)
        selected = names[i] == app.selectedType
        drawRect(left, top, w, h, fill='dimGray',
                 border='gold' if selected else 'white',
                 borderWidth=3 if selected else 1)
        drawLabel(f"{i+1}. {info['name']}", left + w/2, top + 22, size=15, fill='white')
        drawLabel(f"{info['cost']} coins", left + w/2, top + 44, size=13, fill='gold')

    # Start Wave button (grayed out while a wave is running).
    left, top, w, h = waveButton(app)
    fill = 'darkGray' if app.waveActive else 'seaGreen'
    drawRect(left, top, w, h, fill=fill, border='white')
    drawLabel('Start Wave (Space)', left + w/2, top + h/2, size=15, fill='white', bold=True)

    left, top, w, h = quitButton(app)
    drawRect(left, top, w, h, fill='fireBrick', border='white')
    drawLabel('Quit', left + w/2, top + h/2, size=22, fill='white', bold=True)

def drawGame(app):
    mapData = app.maps[app.selectedMap]
    drawRect(0, 0, app.barLeft, app.height, fill=mapData['bgColor'])
    drawDecorations(mapData)
    drawPath(mapData)
    drawTowers(app)
    drawDroids(app)
    drawShots(app)
    # Status message strip along the bottom of the map.
    if app.message != '':
        drawRect(0, app.height - 30, app.barLeft, 30, fill='black', opacity=60)
        drawLabel(app.message, app.barLeft / 2, app.height - 15, size=16, fill='white')
    drawPanel(app)

def drawGameOver(app):
    drawRect(0, 0, app.width, app.height, fill='black', opacity=70)
    if app.won:
        drawLabel('The Republic is victorious!', 400, 350, size=40, fill='gold', bold=True)
    else:
        drawLabel('The droids broke through...', 400, 350, size=40, fill='red', bold=True)
    drawLabel(f'Reached wave {app.waveNumber}', 400, 410, size=24, fill='white')
    drawLabel('Click anywhere to return to the title screen', 400, 460, size=18, fill='white')

#############################################
# 16. Run
#############################################
runApp(800, 800)
