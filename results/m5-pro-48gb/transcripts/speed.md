# Speed-test transcripts: m5-pro-48gb

| # | Entry |
|---:|---|
| 1 | [code run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#code-run0-lm-studio-splash-193--dflash2-64k-context) |
| 2 | [code run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#code-run1-lm-studio-splash-193--dflash2-64k-context) |
| 3 | [prose run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#prose-run0-lm-studio-splash-193--dflash2-64k-context) |
| 4 | [prose run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#prose-run1-lm-studio-splash-193--dflash2-64k-context) |
| 5 | [think run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#think-run0-lm-studio-splash-193--dflash2-64k-context) |
| 6 | [think run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#think-run1-lm-studio-splash-193--dflash2-64k-context) |
| 7 | [conc3 run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#conc3-run0-lm-studio-splash-193--dflash2-64k-context) |
| 8 | [conc3 run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#conc3-run1-lm-studio-splash-193--dflash2-64k-context) |
| 9 | [conc3 run=2 (LM Studio Splash 1.9.3 + DFlash2, 64K context)](#conc3-run2-lm-studio-splash-193--dflash2-64k-context) |
| 10 | [code run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#code-run0-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 11 | [code run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#code-run1-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 12 | [prose run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#prose-run0-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 13 | [prose run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#prose-run1-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 14 | [think run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#think-run0-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 15 | [think run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#think-run1-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 16 | [conc3 run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#conc3-run0-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 17 | [conc3 run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#conc3-run1-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 18 | [conc3 run=2 (baseline: LM Studio MLX (oMLX) + MTP depth 2)](#conc3-run2-baseline-lm-studio-mlx-omlx--mtp-depth-2) |
| 19 | [code run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#code-run0-lm-studio-splash-193--dflash2-200k-context) |
| 20 | [code run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#code-run1-lm-studio-splash-193--dflash2-200k-context) |
| 21 | [prose run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#prose-run0-lm-studio-splash-193--dflash2-200k-context) |
| 22 | [prose run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#prose-run1-lm-studio-splash-193--dflash2-200k-context) |
| 23 | [think run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#think-run0-lm-studio-splash-193--dflash2-200k-context) |
| 24 | [think run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#think-run1-lm-studio-splash-193--dflash2-200k-context) |
| 25 | [conc3 run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#conc3-run0-lm-studio-splash-193--dflash2-200k-context) |
| 26 | [conc3 run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#conc3-run1-lm-studio-splash-193--dflash2-200k-context) |
| 27 | [conc3 run=2 (LM Studio Splash 1.9.3 + DFlash2, 200K context)](#conc3-run2-lm-studio-splash-193--dflash2-200k-context) |

### code run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 3000 · time: 14.12s · 212.5 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (188 chars)</summary>

````text
Write a single-file HTML5 canvas platformer: tile map, acceleration, gravity, jumping, coins, patrolling enemies, HUD score, plus enemy stomping, camera, and win/respawn. Output code only.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center;}
  canvas{background:#87ceeb;box-shadow:0 0 20px #000;}
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// ---------------- Level ----------------
// # ground, B brick, C coin, E enemy spawn, P player spawn
const level = [
"                                        ",
"                                        ",
"                 C                      ",
"                BBB          C          ",
"         C                   B          ",
"        BBB      C  C        BB     C   ",
"                  BBB                 B ",
"   C     C                       C   BB ",
"  BBB   BBB      E      E      BBB      ",
"                    C                   ",
"          E       BBBB      E     C  C  ",
"BBBB   C      C                  BBBBB  ",
"          C  BBBB    C   C            P ",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
];
const COLS = level[0].length, ROWS = level.length;
const WORLD_W = COLS * TILE, WORLD_H = ROWS * TILE;

let tiles, coins, enemies, player;

function tileAt(cx, cy){
  if (cx < 0 || cx >= COLS) return "#";
  if (cy < 0 || cy >= ROWS) return " ";
  return tiles[cy][cx];
}
function solidAt(cx, cy){
  const t = tileAt(cx, cy);
  return t === "#" || t === "B";
}

function buildLevel(){
  tiles = []; coins = []; enemies = [];
  let px = 64, py = 64;
  for (let y = 0; y < ROWS; y++){
    tiles.push(level[y].split(""));
    for (let x = 0; x < COLS; x++){
      const c = tiles[y][x];
      if (c === "C"){ coins.push({x:x*TILE+TILE/2, y:y*TILE+TILE/2, r:8, taken:false, bob:Math.random()*6.28}); tiles[y][x] = " "; }
      else if (c === "E"){ enemies.push(makeEnemy(x*TILE, y*TILE)); tiles[y][x] = " "; }
      else if (c === "P"){ px = x*TILE; py = y*TILE; tiles[y][x] = " "; }
    }
  }
  player = makePlayer(px, py);
}

// ---------------- Entities ----------------
function makePlayer(x, y){
  return {
    x, y, w:22, h:28,
    vx:0, vy:0,
    accel:0.5, decel:0.35, maxSpeed:4.2, airAccel:0.3,
    jumpV:-9.5, gravity:0.45,
    onGround:false, coyote:0, jumpBuffer:0,
    facing:1, score:0, lives:3, invuln:0, dead:false
  };
}

function makeEnemy(x, y){
  return {
    x, y:y + (TILE - 26), w:26, h:26,
    vx:1.1, vy:0, gravity:0.45,
    dir:1, alive:true, squash:0,
    minX:0, maxX:0
  };
}

// ---------------- Input ----------------
const keys = {};
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","Space","KeyW"].includes(e.code)) e.preventDefault();
});
addEventListener("keyup", e => keys[e.code] = false);

const left  = () => keys.ArrowLeft || keys.KeyA;
const right = () => keys.ArrowRight || keys.KeyD;
const jumpHeld = () => keys.ArrowUp || keys.KeyW || keys.Space;

// ---------------- Physics helpers ----------------
function moveAndCollide(ent){
  ent.hitX = false; ent.hitY = false; ent.ground = false;

  // Horizontal
  ent.x += ent.vx;
  if (ent.vx > 0){
    const rx = ent.x + ent.w;
    const cx = Math.floor(rx / TILE);
    for (let cy = Math.floor(ent.y / TILE); cy <= Math.floor((ent.y + ent.h - 1) / TILE); cy++){
      if (solidAt(cx, cy)){ ent.x = cx * TILE - ent.w - 0.01; ent.vx = 0; ent.hitX = true; break; }
    }
  } else if (ent.vx < 0){
    const cx = Math.floor(ent.x / TILE);
    for (let cy = Math.floor(ent.y / TILE); cy <= Math.floor((ent.y + ent.h - 1) / TILE); cy++){
      if (solidAt(cx, cy)){ ent.x = (cx + 1) * TILE + 0.01; ent.vx = 0; ent.hitX = true; break; }
    }
  }

  // Vertical
  ent.y += ent.vy;
  if (ent.vy > 0){
    const by = ent.y + ent.h;
    const cy = Math.floor(by / TILE);
    for (let cx = Math.floor(ent.x / TILE); cx <= Math.floor((ent.x + ent.w - 1) / TILE); cx++){
      if (solidAt(cx, cy)){ ent.y = cy * TILE - ent.h - 0.01; ent.vy = 0; ent.ground = true; ent.hitY = true; break; }
    }
  } else if (ent.vy < 0){
    const cy = Math.floor(ent.y / TILE);
    for (let cx = Math.floor(ent.x / TILE); cx <= Math.floor((ent.x + ent.w - 1) / TILE); cx++){
      if (solidAt(cx, cy)){ ent.y = (cy + 1) * TILE + 0.01; ent.vy = 0; ent.hitY = true; break; }
    }
  }
}

function overlap(a, b){
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

// ---------------- Update ----------------
let camera = {x:0, y:0};
let time = 0;
let gameOver = false, won = false;

function update(){
  time++;
  if (gameOver || won) return;

  const p = player;

  // Horizontal acceleration
  const acc = p.onGround ? p.accel : p.airAccel;
  if (left()){ p.vx -= acc; p.facing = -1; }
  else if (right()){ p.vx += acc; p.facing = 1; }
  else {
    // friction
    if (p.vx > 0){ p.vx = Math.max(0, p.vx - (p.onGround ? p.decel : 0.05)); }
    else if (p.vx < 0){ p.vx = Math.min(0, p.vx + (p.onGround ? p.decel : 0.05)); }
  }
  p.vx = Math.max(-p.maxSpeed, Math.min(p.maxSpeed, p.vx));

  // Gravity
  p.vy += p.gravity;
  if (p.vy > 12) p.vy = 12;

  // Jump with coyote time + jump buffer + variable height
  if (jumpHeld() && !p._jumpPrev) p.jumpBuffer = 8;
  p._jumpPrev = jumpHeld();
  if (p.jumpBuffer > 0) p.jumpBuffer--;
  if (p.coyote > 0) p.coyote--;

  if (p.jumpBuffer > 0 && p.coyote > 0){
    p.vy = p.jumpV;
    p.jumpBuffer = 0; p.coyote = 0;
  }
  if (!jumpHeld() && p.vy < -4) p.vy = -4; // variable jump

  moveAndCollide(p);
  p.onGround = p.ground;
  p.coyote = p.onGround ? 6 : p.coyote;

  if (p.invuln > 0) p.invuln--;

  // Fell off world
  if (p.y > WORLD_H + 100){
    p.lives--;
    if (p.lives <= 0) gameOver = true;
    else respawnPlayer();
  }

  // Coins
  for (const c of coins){
    if (c.taken) continue;
    const dx = (p.x + p.w/2) - c.x, dy = (p.y + p.h/2) - c.y;
    if (dx*dx + dy*dy < (c.r + 12) * (c.r + 12)){
      c.taken = true;
      p.score += 100;
    }
  }

  // Enemies
  for (const e of enemies){
    if (!e.alive) continue;
    e.vy += e.gravity;
    e.vx = 1.1 * e.dir;
    moveAndCollide(e);

    // Turn at walls or ledge edges
    if (e.hitX) e.dir *= -1;
    else {
      const aheadX = e.dir > 0 ? e.x + e.w + 2 : e.x - 2;
      const footY = e.y + e.h + 4;
      if (!solidAt(Math.floor(aheadX / TILE), Math.floor(footY / TILE))) e.dir *= -1;
    }

    if (overlap(p, e)){
      // Stomp?
      if (p.vy > 0 && p.y + p.h - e.y < 14){
        e.alive = false;
        e.squash = 1;
        p.vy = -7;
        p.score += 250;
      } else if (p.invuln <= 0){
        p.lives--;
        p.invuln = 90;
        p.vy = -6;
        p.vx = (p.x < e.x ? -4 : 4);
        if (p.lives <= 0) gameOver = true;
      }
    }
  }

  // Win: all coins collected
  if (coins.every(c => c.taken)) won = true;

  // Camera
  const tx = p.x + p.w/2 - canvas.width/2;
  const ty = p.y + p.h/2 - canvas.height/2;
  camera.x += (tx - camera.x) * 0.1;
  camera.y += (ty - camera.y) * 0.1;
  camera.x = Math.max(0, Math.min(WORLD_W - canvas.width, camera.x));
  camera.y = Math.max(0, Math.min(WORLD_H - canvas.height, camera.y));
}

function respawnPlayer(){
  // find P spawn: rebuild positions from original level
  for (let y = 0; y < ROWS; y++)
    for (let x = 0; x < COLS; x++)
      if (level[y][x] === "P"){ player.x = x*TILE; player.y = y*TILE; }
  player.vx = 0; player.vy = 0;
}

// ---------------- Render ----------------
function drawTiles(){
  const x0 = Math.floor(camera.x / TILE), x1 = Math.ceil((camera.x + canvas.width) / TILE);
  const y0 = Math.floor(camera.y / TILE), y1 = Math.ceil((camera.y + canvas.height) / TILE);
  for (let y = y0; y <= y1; y++){
    for (let x = x0; x <= x1; x++){
      const t = tileAt(x, y);
      if (t === " ") continue;
      const sx = x * TILE - camera.x, sy = y * TILE - camera.y;
      if (t === "#"){
        ctx.fillStyle = "#6b4a2b";
        ctx.fillRect(sx, sy, TILE, TILE);
        ctx.fillStyle = "#3f9b3f";
        ctx.fillRect(sx, sy, TILE, 8);
      } else
````

### code run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 3000 · time: 14.21s · 211.1 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (84 chars)</summary>

````text
Write a single-file HTML canvas platformer. Keep it complete but reasonably concise.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  body { margin:0; background:#111; display:flex; justify-content:center; align-items:center; height:100vh; }
  canvas { background:#87ceeb; box-shadow:0 0 20px #000; }
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// ---- Tile map (# ground, = platform, C coin, E enemy spawn, P player spawn) ----
const MAP = [
"................................................................",
"................................................................",
"................................................................",
"..............C................................................",
".............===..........................................C....",
".......................C.C..........................=====.....",
".....................=======...........C.......................",
"..........C......................=====........................",
".........===..................................C.C..............",
"...................C.C.................======..................",
"..................=====.........................E..............",
"..P..................................................C.C...C...",
".............................C..................=======........",
"..=====........C.C..........===...............................",
"..............=====..................................E.........",
"...........................E..............C.C.................",
"####################..######################....################",
"####################..######################....################"
];
const COLS = MAP[0].length, ROWS = MAP.length;
const WORLD_W = COLS * TILE, WORLD_H = ROWS * TILE;

let tiles = [], coins = [], enemies = [], player;

function solidAt(cx, cy) {
  if (cx < 0 || cx >= COLS) return true;
  if (cy < 0 || cy >= ROWS) return false;
  return MAP[cy][cx] === "#" || MAP[cy][cx] === "=";
}

function reset() {
  tiles = []; coins = []; enemies = [];
  for (let y = 0; y < ROWS; y++) {
    for (let x = 0; x < COLS; x++) {
      const ch = MAP[y][x];
      if (ch === "C") coins.push({ x: x*TILE+8, y: y*TILE+8, w:16, h:16, taken:false, anim:Math.random()*6 });
      if (ch === "E") enemies.push({ x:x*TILE, y:y*TILE-24, w:28, h:24, vx:60, dir:1, alive:true, anim:0 });
      if (ch === "P") player = { x:x*TILE, y:y*TILE-36, w:24, h:34, vx:0, vy:0, onGround:false, facing:1, invuln:0 };
    }
  }
  score = 0;
  cameraX = 0;
}

let score = 0, cameraX = 0, gameOver = false, won = false;

// ---- Input ----
const keys = {};
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (e.code === "KeyR" && (gameOver || won)) reset();
  if (["ArrowUp","ArrowDown","Space"].includes(e.code)) e.preventDefault();
});
addEventListener("keyup", e => keys[e.code] = false);

function rectsOverlap(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

// ---- Physics helpers: move axis, resolve tile collisions ----
function moveAndCollide(ent, dt) {
  ent.onGround = false;
  // X axis
  ent.x += ent.vx * dt;
  let x0 = Math.floor(ent.x / TILE), x1 = Math.floor((ent.x + ent.w - 0.01) / TILE);
  let y0 = Math.floor(ent.y / TILE), y1 = Math.floor((ent.y + ent.h - 0.01) / TILE);
  if (ent.vx > 0) {
    for (let ty = y0; ty <= y1; ty++) if (solidAt(x1, ty)) { ent.x = x1*TILE - ent.w; ent.vx = 0; break; }
  } else if (ent.vx < 0) {
    for (let ty = y0; ty <= y1; ty++) if (solidAt(x0, ty)) { ent.x = (x0+1)*TILE; ent.vx = 0; break; }
  }
  // Y axis
  ent.y += ent.vy * dt;
  x0 = Math.floor(ent.x / TILE); x1 = Math.floor((ent.x + ent.w - 0.01) / TILE);
  y0 = Math.floor(ent.y / TILE); y1 = Math.floor((ent.y + ent.h - 0.01) / TILE);
  if (ent.vy > 0) {
    for (let tx = x0; tx <= x1; tx++) if (solidAt(tx, y1)) { ent.y = y1*TILE - ent.h; ent.vy = 0; ent.onGround = true; break; }
  } else if (ent.vy < 0) {
    for (let tx = x0; tx <= x1; tx++) if (solidAt(tx, y0)) { ent.y = (y0+1)*TILE; ent.vy = 0; break; }
  }
}

// ---- Update ----
const GRAV = 900, MOVE_ACC = 1400, MAX_SPEED = 220, FRICTION = 1000, JUMP_V = -420;

function update(dt) {
  if (gameOver || won) return;

  // Player horizontal acceleration
  const p = player;
  let input = 0;
  if (keys["ArrowLeft"] || keys["KeyA"]) input -= 1;
  if (keys["ArrowRight"] || keys["KeyD"]) input += 1;

  if (input !== 0) {
    p.vx += input * MOVE_ACC * dt;
    p.vx = Math.max(-MAX_SPEED, Math.min(MAX_SPEED, p.vx));
    p.facing = input;
  } else {
    const f = FRICTION * dt;
    if (Math.abs(p.vx) <= f) p.vx = 0;
    else p.vx -= Math.sign(p.vx) * f;
  }

  // Jump
  if ((keys["ArrowUp"] || keys["Space"] || keys["KeyW"]) && p.onGround) {
    p.vy = JUMP_V;
    p.onGround = false;
  }
  // Variable jump height
  if (!(keys["ArrowUp"] || keys["Space"] || keys["KeyW"]) && p.vy < -150) p.vy = -150;

  p.vy += GRAV * dt;
  p.vy = Math.min(p.vy, 700);
  moveAndCollide(p, dt);

  if (p.invuln > 0) p.invuln -= dt;

  // Fell off world
  if (p.y > WORLD_H + 100) { gameOver = true; }

  // Coins
  for (const c of coins) {
    c.anim += dt * 6;
    if (!c.taken && rectsOverlap(p, c)) { c.taken = true; score += 100; }
  }

  // Enemies
  for (const e of enemies) {
    if (!e.alive) continue;
    e.anim += dt;
    // patrol: walk, flip at walls or ledges
    const aheadX = e.dir > 0 ? e.x + e.w + 2 : e.x - 2;
    const wall = solidAt(Math.floor(aheadX / TILE), Math.floor((e.y + e.h/2) / TILE));
    const ledge = !solidAt(Math.floor(aheadX / TILE), Math.floor((e.y + e.h + 2) / TILE));
    e.vx = e.dir * 60;
    e.vy += GRAV * dt;
    moveAndCollide(e, dt);
    if (wall || ledge) e.dir *= -1;

    if (rectsOverlap(p, e)) {
      if (p.vy > 0 && p.y + p.h - e.y < 14) {
        // stomp
        e.alive = false;
        score += 250;
        p.vy = -260;
      } else if (p.invuln <= 0) {
        p.invuln = 1.2;
        score = Math.max(0, score - 50);
        p.vx = (p.x < e.x ? -1 : 1) * 200;
        p.vy = -200;
      }
    }
  }

  // Win condition: all coins collected
  if (coins.every(c => c.taken)) won = true;

  // Camera
  const target = p.x + p.w/2 - canvas.width/2;
  cameraX += (target - cameraX) * Math.min(1, 6 * dt);
  cameraX = Math.max(0, Math.min(WORLD_W - canvas.width, cameraX));
}

// ---- Render ----
function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  // background gradient
  const g = ctx.createLinearGradient(0, 0, 0, canvas.height);
  g.addColorStop(0, "#87ceeb"); g.addColorStop(1, "#cde9f5");
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // parallax hills
  ctx.fillStyle = "rgba(120,170,130,0.5)";
  for (let i = 0; i < 8; i++) {
    const hx = i * 400 - (cameraX * 0.4) % 400;
    ctx.beginPath();
    ctx.arc(hx, canvas.height - 40, 160, Math.PI, 0);
    ctx.fill();
  }

  ctx.save();
  ctx.translate(-Math.round(cameraX), 0);

  // tiles
  const x0 = Math.max(0, Math.floor(cameraX / TILE));
  const x1 = Math.min(COLS - 1, Math.ceil((cameraX + canvas.width) / TILE));
  for (let y = 0; y < ROWS; y++) {
    for (let x = x0; x <= x1; x++) {
      const ch = MAP[y][x];
      if (ch === "#") {
        ctx.fillStyle = "#6b4a2b";
        ctx.fillRect(x*TILE, y*TILE, TILE, TILE);
        if (!solidAt(x, y-1)) {
          ctx.fillStyle = "#4caf50";
          ctx.fillRect(x*TILE, y*TILE, TILE, 8);
        }
      } else if (ch === "=") {
        ctx.fillStyle = "#8d6e63";
        ctx.fillRect(x*TILE, y*TILE, TILE, 10);
        ctx.fillStyle = "#a1887f";
        ctx.fillRect(x*TILE, y*TILE, TILE, 4);
      }
    }
  }

  // coins
  for (const c of coins) {
    if (c.taken) continue;
    const squeeze = Math.abs(Math.cos(c.anim));
    ctx.save();
    ctx.translate(c.x + 8, c.y + 8 + Math.sin(c.anim) * 2);
    ctx.scale(squeeze, 1);
    ctx.fillStyle = "gold";
    ctx.beginPath(); ctx.arc(0, 0, 8, 0, Math.PI*2); ctx.fill();
    ctx.strokeStyle = "#b8860b"; ctx.lineWidth = 2; ctx.stroke();
    ctx.restore();
  }

  // enemies
  for (const e of enemies) {
    if (!e.alive) continue;
    const wob = Math.sin(e.anim * 10) * 2;
    ctx.fillStyle = "#e53935";
    ctx.beginPath();
    ctx.ellipse(e.x + e.w/2, e.y + e.h/2 + wob*0.3, e.w/2, e.h/2, 0, Math.PI, 0);
    ctx.fill();
    ctx.fillRect(e.x, e.y + e.h/2, e.w, e.h/2);
    // eyes
    ctx.fillStyle = "#fff";
````

### prose run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 3000 · time: 26.48s · 113.3 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (1070 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook. Straightforward — write a well-structured, practical document with headings and bullets. Should be thorough but not bloated. Include severity levels, roles, phases, checklists, evidence handling, communication templates, recovery, lessons learned, appendices (command examples, contact lists, decision trees).

Let me write it well. Mid-size company SOC — so ~500-5000 employees, limited staff, maybe MDR. Include practical details: EDR alerts, VSS deletion, shadow copy deletion, SMB encryption, backup immutability, ransom negotiation, decryption tools, restore order, domain trust validation, Active Directory recovery (critical — AD often forgotten), Kerberos/krbtgt reset, tiered restore, etc.

Include RACI, timelines, escalation criteria, decision points (pay or not), evidence preservation for forensics/legal/insurance, chain of custody, hash verification.

Length: fairly detailed but organized. Use headings and bullets as requested. Maybe some tables sparingly. Let's produce a solid playbook.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** SOC Manager
**Applies to:** All production, corporate, and OT environments
**Review cycle:** Quarterly, or after any Sev-1/Sev-2 ransomware event
**Related docs:** IR Plan, Backup Policy, BCP/DR Plan, Cyber Insurance Policy, Data Classification Standard

---

## 1. Purpose and Scope

- Define a repeatable, time-boxed process for detecting, triaging, containing, eradicating, and recovering from ransomware and ransomware-adjacent events (wipers, encryptors, data-theft/extortion-only, double extortion).
- Cover both **detected-on-endpoint** and **detected-in-backup/restore** scenarios.
- In scope: Windows/Linux servers and endpoints, file shares, NAS/SAN, VMware/Hyper-V, M365/Google Workspace, SaaS data pipelines, hypervisors, and OT/ICS hosts where applicable.
- Out of scope: pure phishing triage, vulnerability management, and patching workflows (referenced, not defined here).

### 1.1 What counts as "ransomware" for this playbook

| Type | Behavior | Primary impact |
|---|---|---|
| Encryptor-only | Files encrypted, no exfil | Availability |
| Double extortion | Encrypt + exfiltrate, theft threat | Availability + confidentiality |
| Extortion-only / leak site | No encryption, data threat only | Confidentiality |
| Wiper | Overwrite/destroy, no recovery key | Availability + integrity |
| Near-ransomware | Mass file rename/modify, partial encryption | Availability |

---

## 2. Severity Classification and Activation

### 2.1 Severity matrix

| Sev | Definition | Examples | Response target |
|---|---|---|---|
| **Sev-1 (Critical)** | Ransomware confirmed or strongly suspected on production; business process down or at risk | File server encrypted; hypervisors encrypted; OT line stopped; domain controllers encrypted | All hands, 24/7 bridge |
| **Sev-2 (High)** | Confirmed on non-critical system, or single host with lateral movement risk | One workstation encrypted; single file share hit | SOC-led, extended hours |
| **Sev-3 (Moderate)** | Suspicion only; no encryption observed | EDR behavioral alert; suspicious SMB writes; canary file triggered | SOC-led, business hours |
| **Sev-4 (Low)** | False positive / benign mass file change | Backup job renaming, archive tool | Ticket closed |

### 2.2 Escalation triggers (auto-escalate to Sev-1)

- Any **domain controller**, **hypervisor**, **PACS/ERP/database server**, or **OT historian** affected.
- **More than 5 hosts** encrypted within 60 minutes.
- **Backups unreachable, degraded, or in use** at time of detection.
- **Ransom note or leak-site post** published.
- **Data exfiltration confirmed** and data is regulated/PII/PHI/IP.
- Encryption observed **during business hours** (implies fast spread or privileged access).

### 2.3 Activation

- SOC analyst declares severity → opens incident ticket in IR tool → assigns incident number (`IR-YYYY-NNN`).
- Sev-1: page IR Commander, SOC Manager, IT Ops Lead, Security Engineering Lead, Comms Lead. Open **bridge line + dedicated Slack/Teams channel** (`#ir-YYYY-nnn-ransom`).
- Sev-2/3: SOC-led; page additional roles only on escalation trigger.

---

## 3. Roles and Responsibilities

| Role | Person/Team | Key responsibilities |
|---|---|---|
| **Incident Commander (IC)** | Security Manager or delegate | Owns decisions, severity, timeline, go/no-go on restore and payment; single voice to exec |
| **SOC Lead / Analyst on duty** | SOC | Detection validation, triage, telemetry collection, IOC hunting, ticket hygiene |
| **IT Ops Lead** | Infrastructure | Network isolation, host actions, restore execution, hypervisor/storage work |
| **System/Endpoint Lead** | End-user Computing | Endpoint rebuilds, imaging, user device triage |
| **Security Engineering Lead** | SecEng | EDR policy, containment tooling, log pipeline integrity, identity recovery |
| **Backup/Storage Owner** | Platform/Storage | Backup catalog verification, immutability, restore orchestration, throughput |
| **App/Business Owner** | Application owners | Functional validation, UAT sign-off, data reconciliation |
| **Data/Database Admin** | DBA | DB integrity checks, application-consistent restore, log shipping |
| **Identity/AD Owner** | Directory Services | AD restore, krbtgt strategy, service accounts, federation |
| **Comms Lead** | Corporate Comms / PMO | Status updates, exec briefings, customer/staff messaging |
| **Legal / Privacy** | Legal, DPO | Regulatory notification, breach analysis, contract/SLA review |
| **Procurement / Finance** | Finance, Procurement | Payment approval, PO/invoice, insurance claim, budget for rebuild |
| **Cyber Insurance Broker** | Broker/Risk | Claim notice, panel vendor approval, coverage confirmation |
| **External Forensics (optional)** | IR firm / MDR | Deep forensics, root cause, court-ready report |
| **External Negotiator (optional)** | Ransomware specialist | Vendor/ransom negotiation, decryption tool sourcing |

**Decision authority defaults**

- Containment actions (isolate, power off, block): **IC or SOC Lead**, no approval needed.
- Rebuild vs. restore: **IC + App Owner**.
- Pay ransom: **CFO + CEO + GC + Board** (see §9.4).
- Declare recovery complete: **IC + Business Owner**.
- Close incident: **IC**, with sign-off from IT Ops and Security.

---

## 4. Phase 0 — Prevention and Readiness (Standing Work)

These controls determine how good the rest of the playbook is. Audit quarterly.

- **Backups**
  - 3-2-1-1-0: three copies, two media, one offsite/offline, **one immutable/log-bucket**, zero errors on last verify.
  - Immutable or object-locked backups with retention ≥ 90 days; air-gapped or logically isolated copy for at least one generation.
  - Backups **not** reachable with the same credentials as production domain (separate backup identity plane).
  - At least one **full restore test per quarter** to an isolated network, including a **file-share restore and a bare-metal server restore**.
  - Backup admin accounts in a separate group, MFA-required, not domain-joined by default.
- **Identity**
  - Two `krbtgt` passwords prepared and documented (for double-reset if ticket-granting ticket compromise is suspected).
  - Tiered admin model: Tier 0 (DC/hypervisor), Tier 1 (server), Tier 2 (workstation). No Tier 2 logon to Tier 0.
  - Privileged accounts: MFA, managed passwords, no standing local admin on servers.
  - Local Administrator Password Solution (or equivalent) rotated and unique.
- **Endpoint/Server hardening**
  - EDR in **block** mode (not just detect) on servers; at minimum detect + auto-isolate on malicious behavior.
  - Attack Surface Reduction rules, Office child-process blocking, LLMNR/NBT-ns/NetBIOS disabled where feasible.
  - SMB signing required; SMBv1 removed; SMB shares audited quarterly for over-permissive ACLs.
  - Application whitelisting or controlled folder access on file servers and OT.
- **Network**
  - Segmentation between corporate, server, DMZ, OT, and backup networks.
  - Default-deny east-west where achievable; admin jump hosts.
  - Egress filtering + logging (needed for exfil detection).
- **Detection**
  - Centralized logs (EDR, firewall, VPN/VDI, M365 audit, DNS, proxy, backup, AD) with ≥ 1 year retention or 13 months hot.
  - **Canary/honey files** on every file share and file server.
  - Detection rules for mass file modification, shadow-copy deletion, `vssadmin`/`wbadmin`, unknown SMB writes, first-seen executables, RDP from unusual sources.
- **Playbook hygiene**
  - Pre-approved **ransomware vendor list** (forensics, negotiation, comms, print/label) with rates and MSA signed.
  - Documented **restore runbook per critical system** (order, dependencies, RTO, owner).
  - Contact sheet (§12.2) printed and stored offline/in password manager with break-glass access.
  - Annual tabletop exercise including a **ransom decision** and a **backup-failure** twist.

---

## 5. Phase 1 — Detection Signals

### 5.1 High-fidelity signals (treat as near-certain)

- Ransom note files (`RESTORE_FILES.txt`, `*.txt`/`*.html` with ransomware family naming) on shares or desktops.
- Mass file extension change (`*.docx` → `*.docx.locked`, `*.abc`, etc.) across a share.
- EDR: mass file-write burst, high entropy writes, encryption API usage, `CryptGenKey`/`BCryptGenKey` chains.
- Deletion or corruption of volume shadow copies (`vssadmin delete shadows`, `wmic shadowcopy delete`).
- Users reporting "everything is `####`" or icons/shortcuts broken; apps failing to open documents.
- Backup job failures or "no backup point in last N hours" alerts.
- Canary file rename/move/delete alerts on file shares.
- Ransom email, phone call, or **leak-site post** naming the company.

### 5.2 Behavioral precursor signals (early warning)

- **Recon/lateral movement:** unusual SMB enumeration, `net group /domain`, BloodHound-like access patterns, spikes in 445 between workstations.
- **Credential access:** LSASS reads, Kerberoasting patterns, unusual logons at 02:00–05:00, logons from a single host to many servers.
- **Remote access:** new VPN/RDP source IPs, MFA fatigue prompts, legacy auth successes, first-seen country logons.
- **Exfiltration:** sustained outbound to a single unknown host, large HTTPS/FTP uploads, DNS tunneling, spikes to cloud storage endpoints.
- **Persistence/defense evasion:** service creation, scheduled tasks, `certutil`/`bitsadmin`/`mshta`/`rundll32` with network args, EDR being uninstalled or blinded, tamper-protection failures.
- **Identity:** new domain admin accounts, group membership changes, SPN changes, unusual GPO edits, DSRM/AD restore events.
- **OT/ICS:** historian write failures, PLC/SCADA reboots, engineering workstation USB inserts.

### 5.3 Signal-to-phase mapping

| Signal | Likely phase | First action |
|---|---|---|
| EDR "suspicious PowerShell + network" | Initial access | Isolate host, pull process tree |
| Canary file renamed on share | Lateral movement / staging | Identify writing principal + source host |
| Shadow copies deleted on server | Pre-encryption | Isolate, check backups immediately |
| Mass extension change on share | Encryption in progress | Isolate writer, freeze share, verify backups |
| Backup job failed 3 days ago | Recovery risk | Escalate to Sev-1 even with no encryption |
| Leak-site post | Post-exfil | Legal/Comms activation, notification clock |

### 5.4 Detection gaps to watch

- Encrypted **NAS/backup appliance** with no EDR — detect via file-extension sampling jobs, share-write rate metrics, or canary files only.
- **Linux/ESXi** encryption — often invisible to Windows-centric rules; use file-modification rate and rename monitoring.
- **Slow encryption** over days (single-host, low priority) — needs trend-based "files modified per hour" baselining.
- **Extortion-only** events with no file changes — only visible via egress/DLP or leak site.

---

## 6. Phase 2 — Triage (First 60 Minutes)

### 6.1 Immediate validation checklist

- [ ] Confirm the alert is real: open the
````

### prose run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 3000 · time: 26.49s · 113.2 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (1929 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook for a mid-size company's SOC. Use headings and bullets. Let me write a comprehensive, practical document. Include phases, severity levels, roles, timelines, detection signals, triage questions, containment steps (technical specifics), eradication, recovery, evidence handling, communication (comms plan, templates), post-incident, appendices (command lists, contact tree, decision criteria for paying ransom), tooling.

Let me structure it well with headings and bullets, keep it detailed but readable.

I'll include:
1. Purpose & scope
2. Roles & responsibilities (IC, comms lead, tech lead, scribe)
3. Severity classification
4. Phase 0: Readiness/prerequisites
5. Detection signals (EDR, SIEM, backups, users, network, honeypots, third-party)
6. Triage (first 30-60 min, key questions, ransomware families, encryption vs exfil vs hybrid, single vs mass, shadow copies, backup validation)
7. Containment (immediate, short-term, decision tree, isolation techniques, account lockdown, credential resets, domain admin, AD FS/Entra, backup isolation)
8. Eradication (persistence, vuln closure, rebuild vs clean, malware removal, patching)
9. Recovery (restore order, validation, staged reconnection, monitoring period)
10. Evidence handling (chain of custody, what to collect, retention, legal/forensic)
11. Communication (internal, exec, board, customers, employees, PR, ransom negotiation, legal/regulatory — breach notification, cyber insurance)
12. Ransom decision framework
13. Post-incident review
14. Appendices: checklists, contact tree, quick commands, KPIs, playbook maintenance

Keep bullets tight. Use tables sparingly maybe — headings and bullets requested. A couple of small tables could be fine but they said headings and bullets; I'll mostly use bullets, maybe one table for severity. I'll keep it bullets.

Length: fairly long, detailed. Let's write.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** Security Operations Center (SOC)
**Applies to:** Production, corporate endpoints, servers, and cloud-hosted workloads
**Review cycle:** Quarterly, or after every Severity 1/2 ransomware event

---

## 1. Purpose and Scope

- Define a repeatable, time-boxed process for detecting, containing, eradicating, and recovering from ransomware and ransomware-adjacent incidents (wipers, encryption-only events, exfil-first "double extortion" events).
- Cover on-prem Windows/Linux environments, VMware/Hyper-V, M365/Google Workspace, SaaS file shares, and backup infrastructure.
- **Out of scope:** Full DFIR engagements for compromise of OT/ICS or manufacturing cells (see companion playbook), and incidents confined to a single SaaS app with no file encryption.

---

## 2. Roles and Responsibilities

- **Incident Commander (IC)** — SOC Manager or designee
  - Declares the incident, sets severity, owns the timeline, makes the call to escalate to full IR or external forensics, approves containment and recovery actions.
- **Technical Lead(s)** — SOC analysts / IR engineers
  - Execute detection, triage, containment, eradication, recovery tasks.
- **Scribe / Timeline Owner** — rotating analyst
  - Maintains a single chronological log of every action, decision, and timestamp. This becomes the post-incident record.
- **Communications Lead** — IT/Corporate Comms
  - Owns all outbound messaging: all-hands, executive updates, customer notices, press statement.
- **Executive Sponsor** — CIO or CISO
  - Approves spend (forensics, emergency rebuild, ransom, downtime windows).
- **Legal / Privacy Counsel**
  - Advises on breach notification, regulator deadlines, contract obligations, ransom payment structure.
- **Cyber Insurance Broker / Carrier**
  - Notified within 24–72 hours of declaration; approves panel vendors and ransom before commitment.
- **External Forensics / Negotiator** (optional, on retainer)
  - Engaged when root cause is unclear, exfil is suspected, or a ransom demand is on the table.

> **Rule:** One person is IC. Everyone else reports to the IC. No parallel command structures.

---

## 3. Severity Classification

| Severity | Definition | Response Target |
|---|---|---|
| **SEV1 – Critical** | Encryption or outage affecting a business-critical system; production down; multiple sites; data exfil suspected | All-hands IR, 24/7, exec briefed hourly |
| **SEV2 – High** | Encryption on a contained subset (one department, one file share, one site); backups suspect | Core IR team, exec briefed twice daily |
| **SEV3 – Moderate** | Single endpoint/server encrypted; clean backups confirmed; no lateral movement | Standard SOC queue, daily updates |
| **SEV4 – Low** | Detection without encryption (dropper found, IOC hit, canary triggered) | Ticket + investigation, weekly summary |

- Escalate one level immediately if: domain/Entra tenant admin accounts are compromised, backup infrastructure is touched, or an OT/manufacturing or revenue system is affected.

---

## 4. Phase 0 — Readiness (Standing Requirements)

- **Detection stack:** EDR on all endpoints/servers with 365-day retention; centralized SIEM; DNS and proxy logs; firewall/VPN logs; M365 audit log; hypervisor and backup logs.
- **Backups:**
  - 3-2-1-1-0 rule: at least one **immutable/object-locked** copy and one **offline/air-gapped** copy.
  - Documented RPO/RTO per system tier; restore tested at least quarterly with a recorded result.
  - Backup credentials stored separately from domain credentials.
- **Access:** Break-glass accounts for hypervisor, backup console, cloud tenant, and firewall — stored in a password vault, tested quarterly.
- **Playbook assets:** Pre-approved comms templates, executive contact tree, legal counsel contacts, insurer hotline, forensic vendor SOW on retainer, ransom negotiator contact.
- **Baselines:** Known-good file hashes, expected share inventory, asset inventory with owner and criticality tier, network diagram.
- **Tabletops:** Annual ransomware exercise including an executive simulation and a restore-timer drill.

---

## 5. Detection Signals

### 5.1 High-confidence, end-of-chain signals
- User reports `.lockbit`, `.akira`, `.safebin`, `.royans`, `.worldwides`, or other unknown file extensions; "files won't open."
- Desktop wallpaper change or ransom note text file (`HOW_TO_RESTORE`, `RESTORE_FILES.txt`, `_README.txt`) in multiple directories or drive roots.
- Sudden spike in write IOPS or file-modification rate on a file server or NAS.
- Endpoint or server reboots into safe mode / fails to boot; services crash-looping.
- Backup job fails, or backup repository reports "no clean restore point in N days."

### 5.2 EDR / behavioral signals
- Mass file creation + rename in a short window (heuristic: >500 files modified by one process in 60 seconds).
- High-entropy or unrecognizable file content written by non-application processes.
- `vssadmin delete shadows`, `wmic shadowcopy delete`, `bcdedit /set {default} recoveryenabled No`, `cipher /w`, `wevtutil cl`, `del /f /q /s`, `fsutil usn` — classic pre-encryption cleanup.
- Suspicious binaries launched from user-writable paths: `\AppData\`, `\ProgramData\`, `\Temp\`, `\Public\`, `\PerfLogs\`.
- Living-off-the-land chains: `mshta`, `rundll32`, `regsvr32`, `certutil`, `bitsadmin`, `msiexec`, `powershell -enc`, `wmic`, `psexec`, `cscript`.
- Process injection, `lsass` access, credential dumping, `ntds.dit` volume shadow copy reads.
- Ransomware-specific artifacts: unique mutexes, `.bat`/`.cmd`/`.ps1` droppers, `cmd.exe /c` spawning from Office apps, `svchost`/`explorer` parent-child anomalies.
- Deception signals: canary/honey files opened, honey accounts used, honey shares accessed.

### 5.3 Identity and access signals
- Impossible-travel or new-country sign-ins; MFA push-bombing; new MFA method registered.
- New or newly-enabled accounts in privileged groups; accounts added to Domain Admins, Enterprise Admins, or cloud Global Admin.
- Kerberoasting / AS-REP roasting bursts; abnormal service ticket requests.
- Login outside business hours followed by file activity on a file server.
- GPO modification, new scheduled task, new service installed across many hosts.
- Entra ID / AD FS compromise indicators (federation token theft, app consent grants).

### 5.4 Network and perimeter signals
- Large outbound transfer to a single external IP/ASN, especially overnight or to an unusual port (FTP, SMB-over-nonstandard, RDP).
- Beaconing / jittered C2 traffic; DNS tunneling; newly registered domain lookups.
- VPN or RDP gateway logins from unfamiliar IPs; spike in RDP connections between servers.
- SMB traffic between workstations (not servers) — indicator of lateral movement.
- Port 445/139 exposed or reachable across segments that shouldn't route.
- Print server, NAS, or backup proxy showing anomalous inbound sessions.

### 5.5 Backup and infrastructure signals
- Backup agent failure on multiple hosts; backup window overrun; repository out of space.
- Immutable repository lock errors or unexpected retention changes.
- Hypervisor VM count anomalies, unexpected snapshots, VMs powered on/off in bulk.
- Storage snapshots consumed by an unknown process.

### 5.6 Human and third-party signals
- Service desk ticket spike from one site or department.
- Vendor/managed service provider notification (MSP alert, EDR vendor escalation, threat intel push).
- Dark web / broker mention, researcher email, or customer report of exposed data.
- Payment/ERP/AP invoice for a Bitcoin address matching a demand.

---

## 6. Phase 1 — Triage (First 30–60 Minutes)

### 6.1 Declare and staff
- IC acknowledges the alert, assigns severity, opens an incident channel (bridge + chat + shared timeline doc).
- Notify: SOC lead → IC → IT ops lead → Comms → Executive sponsor. Notify insurer within 24 hours.
- Start the **timeline log** immediately (UTC and local time, action, actor, evidence link).

### 6.2 Answer the eight triage questions
- **What is encrypted / affected?** Which hosts, shares, VMs, apps, sites, business processes? Quantify (file count, GB, users, tickets).
- **Is it still spreading?** Check for ongoing encryption activity in the last 15 minutes. Active encryption changes containment urgency.
- **Is it encryption-only or exfil-first?** Look for large outbound transfers, staging directories (`\Temp`, `C:\ProgramData`), archive files (`.zip`, `.7z`, `.rar`), and ransom-note language referencing "stolen data."
- **What's the entry point?** Phishing email, exploited VPN (e.g., CVE-based edge appliance), exposed RDP, third-party vendor, unpatched server, USB, or insider.
- **What's the dwell time?** First IOC timestamp vs. detection timestamp. Check EDR history back 30–90 days.
- **Are backups clean?** Identify the newest restore point *predating* first encryption. Verify it's not itself encrypted and that it's immutable/offline.
- **Are credentials compromised?** Determine which accounts touched the encrypted hosts — especially service accounts, admins, and any account with domain or tenant-wide rights.
- **Is there a data privacy angle?** PII, PHI, payment data, IP, or regulated data on affected systems → triggers legal/notification track.

### 6.3 Quick evidence snapshot (before anything is changed)
- Screenshot or photograph ransom notes and encrypted file listings.
- Capture the ransom note text verbatim (used for family attribution and negotiator briefing).
- Export EDR process tree for the first malicious process on the patient-zero host.
- Record hostnames, IPs, file paths, and timestamps of the earliest affected asset.
- **Do not** reboot, delete files, run AV cleanup, or restore anything yet — these destroy evidence.

### 6.4 Initial containment decision
- If encryption is **active** and business-critical: contain first, investigate second.
- If encryption is **complete and static** with clean backups: preserve evidence, then investigate, then restore.
- If **exfil is suspected** and data sensitivity is high: treat as a potential breach; slow down bulk deletion/rewrites until forensic imaging is done.

---

## 7. Phase 2 — Containment

### 7.1 Immediate actions (0–4 hours)
- **Isolate affected hosts:** EDR network containment (preferred) or move to an isolated VLAN. Isolate, don't power off, unless the host is unresponsive or evidence is already captured.
- **Preserve, don't wipe:** Take a memory capture and/or disk image on the patient-zero and any host that ran the dropper before remediation.
- **Block at the
````

### think run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 1898 · time: 10.97s · 173.0 tok/s · finish: stop · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (2025 chars)</summary>

````text
Write a swept AABB function. Standard approach: expand target by mover's dimensions, ray-cast from mover's center (or use entry/exit times per axis).

Let me write it carefully.

mover = (x,y,w,h), target = (x,y,w,h), velocity = (vx,vy) displacement over the step.

Broadphase: expand target by mover size → rect (tx - mw, ty - mh, tw + mw, th + mh). Ray from mover position (x,y) with direction velocity. Use slab method.

Edge cases: velocity zero on an axis → require overlap on that axis. Already overlapping at t=0 → return 0. Also handle degenerate zero-width boxes? Keep simple.

Implementation:

```python
def swept_aabb(mover, velocity, target):
    mx, my, mw, mh = mover
    tx, ty, tw, th = target
    vx, vy = velocity

    # expand target by mover's extents; ray from mover's top-left corner
    ex, ey = tx - mw, ty - mh
    ew, eh = tw + mw, th + mh

    # entry/exit slabs
    if vx > 0:
        tmin_x = (ex - (mx + mw)) / vx
        tmax_x = ((ex + ew) - mx) / vx
    elif vx < 0:
        tmin_x = ((ex + ew) - (mx + mw)) / vx
        tmax_x = (ex - (mx + mw)) / vx
    else:
        if mx + mw <= ex or mx >= ex + ew: return None
        tmin_x = -inf; tmax_x = inf
    ...
```

Then tmin = max(tmin_x, tmin_y), tmax = min(...). If tmin > tmax or tmax < 0 or tmin > 1 → None. If tmin < 0 → already overlapping (or entered before) → return 0.0? Careful: if tmin<0 and tmax>0, they overlap at start → return 0.0. If tmax<0 → passed → None.

Also note the mover's top-left corner ray approach handles the initial overlap case correctly.

Also mention normal vector optionally — but spec says return time or None. Could add optional return_normal param. Keep brief, mention it.

Let me write final code with docstring and a quick test.

Also handle zero-size velocity both zero: then if overlapping return 0 else None. The slab code handles: vx==0 and vy==0 → both checks are overlap tests; if both overlap, tmin=tmax=-inf → tmin<=tmax, tmax<0 false (inf), tmin>1 false → tmin<0 → return 0.0. Good.

Write it.
````

</details>

**Output**

````text
## Idea

Classic "swept AABB" = ray-cast against an **expanded** target.

1. Grow the target by the mover's width/height (Minkowski sum). Now the mover can be treated as a point at its top-left corner.
2. Cast the ray `p + t·v`, `t ∈ [0,1]`, against that big box using the slab method: each axis gives an entry time `tmin` and exit time `tmax`.
3. `t_enter = max(tmin_x, tmin_y)`, `t_exit = min(tmax_x, tmax_y)`. First contact exists iff `t_enter ≤ t_exit`, `t_exit ≥ 0`, and `t_enter ≤ 1`.
4. Zero velocity on an axis degenerates to a static overlap test on that axis (no division). If `t_enter < 0` the boxes already touch at `t=0`, so clamp to `0.0`.

## Code

```python
def swept_aabb(mover, velocity, target, return_normal=False):
    """First contact time t in [0, 1] between a moving box and a static box.

    mover, target : (x, y, w, h) with (x, y) the top-left corner (y may point
                    either way; the math is axis-symmetric).
    velocity      : (vx, vy) total displacement over the step, not per-second.
    return_normal : if True, return (t, (nx, ny)) instead of just t.

    Returns None when there is no contact within the step.
    """
    mx, my, mw, mh = mover
    tx, ty, tw, th = target
    vx, vy = velocity

    # Minkowski-expand the target by the mover's size.
    ex, ey = tx - mw, ty - mh
    ew, eh = tw + mw, th + mh

    INF = float("inf")

    def slab(p, size, lo, hi, v):
        """Return (t_enter, t_exit) for one axis."""
        if v > 0.0:
            return (lo - (p + size)) / v, (hi - p) / v
        if v < 0.0:
            return (hi - (p + size)) / v, (lo - p) / v
        # Static on this axis: must already overlap.
        if p + size <= lo or p >= hi:
            return INF, -INF          # never overlaps
        return -INF, INF              # always overlaps

    tmin_x, tmax_x = slab(mx, mw, ex, ex + ew, vx)
    tmin_y, tmax_y = slab(my, mh, ey, ey + eh, vy)

    t_enter = max(tmin_x, tmin_y)
    t_exit = min(tmax_x, tmax_y)

    if t_enter > t_exit or t_exit < 0.0 or t_enter > 1.0:
        return None                    # no contact this step

    t = max(t_enter, 0.0)              # already overlapping -> contact now

    if not return_normal:
        return t

    # Normal of the axis that was hit last (the one that produced t_enter).
    if tmin_x >= tmin_y:
        n = (-1.0, 0.0) if vx > 0 else (1.0, 0.0)
    else:
        n = (0.0, -1.0) if vy > 0 else (0.0, 1.0)
    return t, n


if __name__ == "__main__":
    m = (0.0, 0.0, 1.0, 1.0)
    print(swept_aabb(m, (4.0, 0.0), (3.0, 0.0, 1.0, 1.0)))  # 0.75
    print(swept_aabb(m, (4.0, 0.0), (3.0, 5.0, 1.0, 1.0)))  # None
    print(swept_aabb(m, (0.0, 3.0), (0.0, 1.0, 1.0, 1.0)))  # 0.333...
    print(swept_aabb(m, (1.0, 0.0), (0.5, 0.0, 1.0, 1.0)))  # 0.0 (overlap)
    print(swept_aabb(m, (2.0, 2.0), (3.0, 0.0, 1.0, 1.0), True))  # corner-ish
```

## Notes for a platformer

- **Corner hits** (both `tmin_x == tmin_y`) are returned as a single axis normal by the tie-break above; if you want proper corner resolution, check whether the previous position overlapped on the *other* axis and prefer that normal.
- **Resolution loop:** move `mover += velocity * t`, then re-run with the remaining `(1 - t) * velocity` (usually 1–3 iterations) so you can slide along walls and stack against multiple boxes. Shrink the remaining time by a small epsilon (e.g. `1e-6`) to avoid re-detecting the same contact.
- **One-way platforms:** skip the sweep when `vy <= 0` (or when the mover's feet were already below the platform's top).
- Use consistent units: `velocity` here is the *displacement for this frame*, so gravity-integrated velocity is already scaled by `dt`.
````

### think run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 1184 · time: 7.45s · 159.0 tok/s · finish: stop · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (1058 chars)</summary>

````text
Write swept AABB: standard approach — expand target by mover size, ray cast from mover center (or use Minkowski sum), slab method. Handle static overlap (t=0) and zero velocity axes.

Let me write it carefully.

mover = (x,y,w,h), target same. Minkowski: target expanded by mover's w,h: ex = x - w, ey = y - h, ew = w + w_t, eh = h + h_t. Then ray from mover position (x,y) with direction velocity. Find entry/exit times per axis.

Standard slab:
- if vx == 0: check overlap in x: if mover_x < ex or mover_x > ex+ew → None. else tx0=-inf, tx1=inf.
- else t1 = (ex - x)/vx, t2 = (ex+ew - x)/vx, swap so t0<=t1.
Similarly y. tmin = max(tx0,ty0), tmax = min(tx1,ty1). If tmin > tmax or tmax < 0 or tmin >= 1 → None. If tmin < 0 → already overlapping, return 0. Else return tmin.

Edge: tmin < 0 but tmax >= 0 means overlap at start → return 0.0.

Also degenerate zero-size boxes fine.

Note y direction: use consistent math (y up or down doesn't matter since we just do algebra).

Return tmin clamped to [0,1].

Also mention normal axis optionally — keep brief.
````

</details>

**Output**

````text
## Idea

Swept AABB = **Minkowski sum + ray cast**. Shrink the moving box to a point and grow the target box by the mover's width/height. Now you just need the first time the point enters the grown box while traveling along `velocity` — the classic slab test, solved per axis:

- For each axis, compute entry/exit times `t0, t1` of the interval where the point is inside that slab.
- `tmin = max(entry_x, entry_y)`, `tmax = min(exit_x, exit_y)`.
- Contact exists iff `tmin <= tmax`, `tmax >= 0`, and `tmin < 1`.
- If `tmin < 0`, the boxes already overlap at the start → return `0.0`.
- Zero velocity on an axis means that axis is a static overlap test (no time interval).

This gives exact first-contact time and, importantly, handles the corner case where a fast mover would otherwise tunnel through the target.

```python
def swept_aabb(mover, velocity, target):
    """
    Time of first contact in [0, 1], or None if no hit during the move.

    mover, target : (x, y, w, h)  -- x,y = min corner (any consistent axis direction)
    velocity      : (vx, vy)      -- total displacement over the frame
    returns       : float in [0, 1] or None
    """
    mx, my, mw, mh = mover
    tx, ty, tw, th = target
    vx, vy = velocity

    # Minkowski sum: grow target by mover's size, mover becomes a point.
    ex, ey = tx - mw, ty - mh
    ew, eh = mw + tw, mh + th

    # Per-axis slab intervals [t0, t1] of overlap.
    if vx == 0.0:
        if mx < ex or mx > ex + ew:
            return None
        tx0, tx1 = float("-inf"), float("inf")
    else:
        a = (ex - mx) / vx
        b = (ex + ew - mx) / vx
        tx0, tx1 = (a, b) if a <= b else (b, a)

    if vy == 0.0:
        if my < ey or my > ey + eh:
            return None
        ty0, ty1 = float("-inf"), float("inf")
    else:
        a = (ey - my) / vy
        b = (ey + eh - my) / vy
        ty0, ty1 = (a, b) if a <= b else (b, a)

    tmin = max(tx0, ty0)
    tmax = min(tx1, ty1)

    if tmin > tmax or tmax < 0.0 or tmin >= 1.0:
        return None
    return max(tmin, 0.0)   # tmin < 0  =>  already touching at t = 0
```

## Notes

- **Contact normal:** the axis achieving `tmin` is the collision axis (`x` if `tx0 >= ty0`, else `y`), with sign `-sign(v)` — useful for resolving slides.
- **Starting overlap:** returns `0.0`; if you want to ignore pre-existing overlap (e.g. spawn inside a wall), test `tmin >= 0` instead of clamping.
- **Degenerate boxes** (w or h == 0) work fine; a zero-size mover is a pure ray cast.
- For a platformer you typically call this once per axis (move X, then Y) or use it for the first hit and then re-sweep the remainder with the slide velocity.
````

### conc3 run=0 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 2000 · time: 11.43s · 174.9 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (106 chars)</summary>

````text
Write a single HTML file containing a canvas platformer: tilemap, physics, coins, patrolling enemies, HUD.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  body { margin: 0; background: #111; display: flex; justify-content: center; align-items: center; height: 100vh; }
  canvas { background: #87ceeb; image-rendering: pixelated; }
</style>
</head>
<body>
<canvas id="game" width="800" height="480"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// ---- Tile map ----
// # ground, = platform, . empty
const MAP = [
  "................................................................",
  "................................................................",
  "................................................................",
  "................................................................",
  "..................===....................===....................",
  "................................................................",
  "..........===..............===.......................===........",
  "................................................................",
  "......===.........................===...........................",
  "................................................................",
  ".......................===....................==...........",
  "................................................................",
  "..###....###....####.........####....###....####....############",
  "..###....###....####.........####....###....####....############",
  "................................................................",
  "..###....###....####.........####....###....####....############",
];
const ROWS = MAP.length, COLS = MAP[0].length;
const WORLD_W = COLS * TILE, WORLD_H = ROWS * TILE;

const solid = (c, r) => {
  if (c < 0 || c >= COLS) return true;
  if (r < 0 || r >= ROWS) return r >= ROWS;
  const ch = MAP[r][c];
  return ch === "#" || ch === "=";
};

function drawMap() {
  for (let r = 0; r < ROWS; r++) {
    for (let c = 0; c < COLS; c++) {
      const ch = MAP[r][c];
      if (ch === "#") {
        ctx.fillStyle = "#6b4226";
        ctx.fillRect(c * TILE, r * TILE, TILE, TILE);
        ctx.fillStyle = "#3f9b3f";
        ctx.fillRect(c * TILE, r * TILE, TILE, 6);
      } else if (ch === "=") {
        ctx.fillStyle = "#a0703c";
        ctx.fillRect(c * TILE, r * TILE, TILE, 10);
        ctx.fillStyle = "#7a5228";
        ctx.fillRect(c * TILE, r * TILE + 10, TILE, 3);
      }
    }
  }
}

// ---- Input ----
const keys = {};
addEventListener("keydown", e => { keys[e.code] = true; if (["Space","ArrowUp","ArrowDown"].includes(e.code)) e.preventDefault(); });
addEventListener("keyup", e => keys[e.code] = false);

// ---- Player ----
const player = {
  x: 2 * TILE, y: 10 * TILE,
  w: 22, h: 30,
  vx: 0, vy: 0,
  speed: 0.5, maxSpeed: 4, friction: 0.85,
  jumpPower: -11, gravity: 0.5,
  onGround: false,
  facing: 1
};

function moveAndCollide(e) {
  e.onGround = false;
  // Horizontal
  e.x += e.vx;
  if (e.vx > 0) {
    const right = e.x + e.w;
    const c = Math.floor(right / TILE);
    for (let r = Math.floor(e.y / TILE); r <= Math.floor((e.y + e.h - 1) / TILE); r++) {
      if (solid(c, r)) { e.x = c * TILE - e.w - 0.01; e.vx = 0; e.hitWall = 1; break; }
    }
  } else if (e.vx < 0) {
    const c = Math.floor(e.x / TILE);
    for (let r = Math.floor(e.y / TILE); r <= Math.floor((e.y + e.h - 1) / TILE); r++) {
      if (solid(c, r)) { e.x = (c + 1) * TILE + 0.01; e.vx = 0; e.hitWall = -1; break; }
    }
  }
  // Vertical
  e.y += e.vy;
  if (e.vy > 0) {
    const bottom = e.y + e.h;
    const r = Math.floor(bottom / TILE);
    for (let c = Math.floor(e.x / TILE); c <= Math.floor((e.x + e.w - 1) / TILE); c++) {
      if (solid(c, r)) { e.y = r * TILE - e.h - 0.01; e.vy = 0; e.onGround = true; break; }
    }
  } else if (e.vy < 0) {
    const c2r = Math.floor(e.y / TILE);
    for (let c = Math.floor(e.x / TILE); c <= Math.floor((e.x + e.w - 1) / TILE); c++) {
      if (solid(c, c2r)) { e.y = (c2r + 1) * TILE + 0.01; e.vy = 0; break; }
    }
  }
}

// ---- Coins ----
const coins = [];
for (let r = 0; r < ROWS; r++)
  for (let c = 0; c < COLS; c++)
    if (MAP[r][c] === "o") coins.push({ x: c * TILE + 16, y: r * TILE + 16, r: 8, alive: true });
// Add coins on platforms and ground
[[11,4],[12,4],[13,4],[31,4],[32,4],[10,6],[11,6],[26,6],[27,6],[51,6],[52,6],[6,8],[7,8],[34,8],[35,8],[23,10],[24,10],[45,10],[46,10],[5,12],[15,12],[25,12],[35,12],[45,12],[55,12],[60,12]].forEach(([c,r]) => {
  coins.push({ x: c * TILE + 16, y: r * TILE + 16, r: 8, alive: true });
});

// ---- Enemies ----
const enemies = [];
function makeEnemy(tx, ty) {
  enemies.push({
    x: tx * TILE + 3, y: ty * TILE - 20,
    w: 26, h: 20, vx: 1.2, vy: 0,
    alive: true, hitWall: 0, onGround: false
  });
}
makeEnemy(8, 12); makeEnemy(20, 12); makeEnemy(30, 12); makeEnemy(40, 12); makeEnemy(50, 12); makeEnemy(58, 12);

function updateEnemy(e) {
  e.hitWall = 0;
  e.vy += player.gravity;
  if (e.vy > 12) e.vy = 12;
  e.vx = Math.sign(e.vx) * 1.2;
  moveAndCollide(e);
  if (e.hitWall) e.vx = -e.vx;
  // Turn at ledge edges
  if (e.onGround) {
    const aheadX = e.vx > 0 ? e.x + e.w + 2 : e.x - 2;
    const belowC = Math.floor(aheadX / TILE);
    const belowR = Math.floor((e.y + e.h + 2) / TILE);
    if (!solid(belowC, belowR)) e.vx = -e.vx;
  }
}

// ---- Camera ----
let camX = 0;

// ---- Score / HUD ----
let score = 0;
let coinsCollected = 0;

// ---- Game loop ----
let last = performance.now();
function loop(now) {
  const dt = Math.min((now - last) / 16.6
````

### conc3 run=1 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 2000 · time: 29.81s · 67.1 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (2311 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook. Headings and bullets. Let me write a thorough, practical document.

Structure:
1. Purpose & Scope
2. Roles & Responsibilities (SOC, IR lead, comms, legal, IT, exec)
3. Severity classification / activation criteria
4. Phase 0: Readiness / prerequisites (backups, logging, EDR, contacts, ransomware decision tree)
5. Phase 1: Detection signals (EDR, backup failures, VSS deletion, shadow copy deletion, mass file writes, entropy, SMB write storms, honeypot files, decoy files, login anomalies, impossible travel, VPN/rdp spikes, LDAP/AD changes, GPO changes, DNS beaconing, C2, unusual file extensions, file rename patterns, alerts from AV, user reports, backup agent errors, canary/honey files, Sysmon event IDs, NetApp/WMI, Windows Event IDs 4688, 4624 type 10, 7045 service install, VSSADMIN delete shadows, wsappc, etc.)
6. Phase 2: Triage & validation (questions to ask, scoping, encryption vs. exfil vs. wiper, encryption status, is it still encrypting, ransom note, variant identification via ID Ransomware / Cl0p, BlackCat, Akira, LockBit, Royal, Mallox ESXi, etc.)
7. Phase 3: Containment (short-term, network isolation, EDR isolation, account disable, AD recovery mode considerations, tiered containment, backup isolation, don't power off, preserve memory, decision framework)
8. Phase 4: Investigation / scoping / evidence handling (chain of custody, imaging, log preservation, timeline, patient zero, initial access vector, exfil volume, dwell time)
9. Phase 5: Eradication (rebuild vs. restore, clean credentials, Kerberos KRBTGT twice, AD cleanup, persistence removal, patch, MFA, close initial access vector)
10. Phase 6: Recovery (restore tiers, order of operations, validation, staged reconnection, monitoring for re-encryption, business sign-off)
11. Phase 7: Communication (internal, exec, board, customers, staff, legal, cyber insurance, regulator, PR, ransom payment decision)
12. Phase 8: Post-incident (lessons learned, metrics, roadmap)
13. Appendices: contact tree, ransom note decision matrix, evidence checklist, command snippets, severity table, tabletop scenarios, KPIs.

Include specifics: event IDs, commands, timelines (T+0, T+1h etc.). Make it detailed but readable. Use tables where helpful.

Let me write it well.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** Security Operations Center (SOC)
**Applies to:** All production, corporate, OT, and cloud environments
**Review cadence:** Every 6 months, or after any P1/P2 incident or major architecture change

---

## 1. Purpose and Scope

This playbook defines how the SOC detects, triages, contains, eradicates, recovers from, and learns from ransomware and ransomware-adjacent events (encryption, exfiltration-only, double extortion, wipers, and encryption of backups).

**In scope:** Windows/Linux servers and workstations, VMware/Hyper-V, ESXi, NAS/file servers, M365/Google Workspace, SaaS file shares, OT/ICS endpoints, VPN and remote access, identity provider (Entra ID/AD), and cloud infrastructure.

**Out of scope (but referenced):** Full-site disaster recovery, physical damage events, and non-malicious data loss.

---

## 2. Activation and Severity Classification

| Severity | Definition | Response | Notification |
|---|---|---|---|
| **P1 – Critical** | Encryption confirmed on ≥1 production system, or any domain controller, ESXi host, backup server, or file server; or business-critical process down | Full IR team activated, bridge open 24/7 | CISO, CIO, CEO, Legal, Comms within 60 min |
| **P2 – High** | Single workstation/laptop encrypted; or strong evidence of encryption in progress but unconfirmed scope | IR lead + SOC lead | CISO, service owner |
| **P3 – Medium** | Suspicious behavior consistent with pre-ransomware (recon, credential access, C2) with no encryption | SOC-led investigation | CISO daily summary |
| **P4 – Low** | Alert-only, benign true positive | Ticket + close | None |

**Activation triggers:**
- Any user report of "files look weird," "can't open my files," or a ransom note.
- EDR detection of mass file modification, shadow copy deletion, or known ransomware family.
- Backup job failure or restore-point anomaly on a protected server.
- Honeypot/canary file triggered.
- Any alert naming a known ransomware family or its tooling (e.g., Cobalt Strike, AnyDesk, SharpHound, Velociraptor used by attacker).

---

## 3. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| **SOC Analyst (Tier 1/2)** | Alert intake, triage, evidence capture, ticket ownership, timeline building |
| **IR Lead / Incident Commander** | Single decision owner; declares severity, sets strategy, runs bridge |
| **SOC Lead** | Coordinates analysts, ensures evidence completeness, maintains log of actions |
| **IT Infrastructure Lead** | Isolation, rebuilds, restore execution, hypervisor/storage actions |
| **Identity/AD Lead** | Account and trust remediation, Kerberos, tier-0 cleanup |
| **Network Lead** | Segmentation, firewall/VPN changes, DNS/proxy controls |
| **Data Protection / Backup Lead** | Backup inventory, snapshot integrity, restore sequencing, air-gap access |
| **Security Engineer** | EDR policy, detection tuning, forensic imaging, tooling |
| **Legal / Privacy** | Contractual notification duties, breach analysis, ransom agreement review |
| **Communications** | Internal/external messaging, holding statements, customer comms |
| **Executive Sponsor (CEO/CIO)** | Approves spend, downtime tolerance, and payment decision |
| **Cyber Insurance Broker/Carrier** | Panel vendor access, consent for costs, notification deadlines |

**Rule of thumb:** One Incident Commander, one written timeline, one decision log. Everything else is optional.

---

## 4. Phase 0 — Readiness (Before the Incident)

- **Backups:** 3-2-1-1-0 rule — production copies, offline/immutable copy, offsite copy, verified restore, zero errors. At least one copy immutable or air-gapped.
- **Backup coverage:** Every server, NAS, ESXi VM, and SaaS source inventoried with RPO/RTO and owner. Backup agents monitored as critically as servers.
- **Logging:** EDR on 100% of endpoints/servers; centralized SIEM; Windows Security, Sysmon, firewall, VPN, M365 audit logs retained ≥12 months hot/warm.
- **Identity:** MFA enforced; privileged accounts separated; tiered admin model; KRBTGT password age tracked.
- **Access:** Out-of-band console access to hypervisors, iLO/iDRAC, and backup appliances that does not depend on the domain.
- **Evidence:** Forensic imaging capability, write blockers, encrypted evidence storage, chain-of-custody template.
- **Contacts:** Ransomware decision tree, insurer panel vendors (forensics, negotiation, legal), 24/7 phone tree, vendor support contracts with SLAs.
- **Playbooks:** Ransomware tabletop run at least annually; include an AD-heavy and an OT-heavy scenario.
- **Pre-negotiation prep:** Known ransom note text, decryption tool availability per family, price benchmarks by data volume.

---

## 5. Phase 1 — Detection Signals

### 5.1 High-Fidelity Signals (treat as confirmed until proven otherwise)

- Mass file modification by a single process across many directories (`vssadmin`, `wbadmin`, `dllhost`, `dllhost.exe`, `taskeng`, `psexesvc`, `msiexec`, `wmiprvse`, or an unusual named process).
- Deletion or corruption of Volume Shadow Copies: `vssadmin delete shadows /all`, `wbadmin delete catalog`, Event ID 8193 / VSS provider errors.
- Files renamed with new extensions (`.lockbit`, `.akira`, `.blackcat`, `.cyberwhale`, `.rk1`, `.mallox`, `.81`, etc.) or a consistent appended suffix.
- Ransom note files dropped (`HOW_TO_RESTORE`, `RESTORE_FILES`, `readme.txt`, `*.hta` note) in many directories.
- Honeypot/canary file accessed or renamed — highest-confidence signal in the environment.
- ESXi hosts with all VMs locked and a note on the datastore; VMs unreadable.
- Backup snapshot failures, "no space" errors, or agent crashes coinciding with file activity
````

### conc3 run=2 (LM Studio Splash 1.9.3 + DFlash2, 64K context)

tokens: 2000 · time: 12.84s · 155.8 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (139 chars)</summary>

````text
Write a single-file HTML5 canvas platformer with tilemap, acceleration, jump, coins, patrolling enemies, and a score HUD. Output code only.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center}
  canvas{background:#87ceeb;box-shadow:0 0 20px #000}
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// Tile map: # ground, B brick, C coin, E enemy spawn, P player spawn
const MAP = [
"                                                                                ",
"                                                                                ",
"                                                                                ",
"              C                          C C                                    ",
"            BBBBB          C            BBBBB              C                    ",
"                                        C   C       C     BBB        C          ",
"   C  C        C            C  C      BBBBBBBBB   BBBBB     C  C    BBB    C  C ",
"   BBBBB      BBB    E                    C   C              BBBB        E BBBB ",
" P            C          C     C  C      BBBBBBB    E  C                BBBBB   ",
"BBBBBB   C    BBB   BBBBBBBBB  BBBBBB         BBBBBBBBBBBB   BBBBB  C          B",
"BBBBBB   BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB  BBBBBBBBBBBBBBBBBBBBBBBBBBBBB   EBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB",
"BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB"
];
const ROWS = MAP.length, COLS = MAP[0].length;
const WORLD_W = COLS * TILE;

const solid = (c, r) => {
  if (c < 0 || c >= COLS) return true;
  if (r < 0 || r >= ROWS) return false;
  return MAP[r][c] === "#" || MAP[r][c] === "B";
};

// --- Entities ---
const player = { x:0, y:0, w:22, h:28, vx:0, vy:0, onGround:false, face:1 };
let coins = [], enemies = [], particles = [];
let score = 0, coinTotal = 0, camX = 0, time = 0, gameOver = false, won = false;

function loadLevel() {
  coins = []; enemies = []; particles = [];
  for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
    const ch = MAP[r][c];
    if (ch === "C") { coins.push({x:c*TILE+8, y:r*TILE+8, w:16, h:16, taken:false, spin:Math.random()*6.28}); coinTotal++; }
    else if (ch === "E") enemies.push({x:c*TILE+2, y:r*TILE+4, w:26, h:26, vx:0.8, dir:1, alive:true, anim:0});
    else if (ch === "P") { player.x = c*TILE+5; player.y = r*TILE; }
  }
  score = 0; camX = 0; gameOver = false; won = false;
}
loadLevel();

// --- Input ---
const keys = {};
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","Space"].includes(e.code)) e.preventDefault();
  if ((gameOver || won) && e.code === "KeyR") loadLevel();
});
addEventListener("keyup", e => keys[e.code] = false);

// --- Physics helpers ---
function moveAndCollide(ent) {
  ent.onGround = false;
  // Horizontal
  ent.x += ent.vx;
  let top = Math.floor(ent.y / TILE), bot = Math.floor((ent.y + ent.h - 1) / TILE);
  if (ent.vx > 0) {
    let col = Math.floor((ent.x + ent.w) / TILE);
    for (let r = top; r <= bot; r++) if (solid(col, r)) { ent.x = col*TILE - ent.w; ent.vx = 0; ent.hitWall = 1; break; }
  } else if (ent.vx < 0) {
    let col = Math.floor(ent.x / TILE);
    for (let r = top; r <= bot; r++) if (solid(col, r)) { ent.x = (col+1)*TILE; ent.vx = 0; ent.hitWall = -1; break; }
  }
  // Vertical
  ent.y += ent.vy;
  let left = Math.floor((ent.x + 2) / TILE), right = Math.floor((ent.x + ent.w - 2) / TILE);
  if (ent.vy > 0) {
    let row = Math.floor((ent.y + ent.h) / TILE);
    for (let c = left; c <= right; c++) if (solid(c, row)) { ent.y = row*TILE - ent.h; ent.vy = 0; ent.onGround = true; break; }
  } else if (ent.vy < 0) {
    let row = Math.floor(ent.y / TILE);
    for (let c = left; c <= right; c++) if (solid(c, row)) { ent.y = (row+1)*TILE; ent.vy = 0; break; }
  }
}

function overlap(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

function burst(x, y, color, n) {
  for (let i = 0; i < n; i++) particles.push({
    x, y, vx:(Math.random()-0.5)*4, vy:-Math.random()*4-1, life:30+Math.random()*20, color
  });
}

// --- Update ---
function update() {
  time++;
  if (gameOver || won) return;

  // Player movement with acceleration & friction
  const ACC = 0.5, MAX = 4.2, FRICTION = 0.82, GRAV = 0.5, JUMP = -10.5;
  let moving = false;
  if (keys.ArrowLeft || keys.KeyA) { player.vx -= ACC; player.face = -1; moving = true; }
  if (keys.ArrowRight || keys.KeyD) { player.vx += ACC; player.face = 1; moving = true; }
  if (!moving && player.onGround) player.vx *= FRICTION;
  player.vx = Math.max(-MAX, Math.min(MAX, player.vx));
  if (Math.abs(player.vx) < 0.05) player.vx = 0;

  if ((keys.ArrowUp || keys.KeyW || keys.Space) && player.onGround) {
    player.vy = JUMP;
    player.onGround = false;
  }
  // Variable jump height
  if (!(keys.ArrowUp || keys.KeyW || keys.Space) && player.vy < -4) player.vy = -4;

  player.vy += GRAV;
  if (player.vy > 12) player.vy = 12;
  player.hitWall = 0;
  moveAndCollide(player);

  // Fell off world
  if (player.y > ROWS * TILE + 100) gameOver = true;

  // Coins
  for (const c of coins) {
    c.spin += 0.1;
    if (!c.taken && overlap(player, c)) {
      c.taken = true; score += 100;
      burst(c.x + 8, c.y + 8, "#ffd700", 8);
      if (coins.every(k => k.taken)) won = true;
    }
  }

  // Enemies patrol
  for (const e of enemies) {
    if (!e.alive) continue;
    e.anim += 0.15;
    e.vx = 0.8 * e.dir;
    e.hitWall = 0;
    e.vy = Math.min(e.vy + GRA
````

### code run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 3000 · time: 29.39s · 102.1 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (642 chars)</summary>

````text
The user is asking for a complete single-file HTML5 canvas platformer. Output only the code. Let me write a solid, complete implementation: tile map, player physics with acceleration and friction, jumping with gravity, AABB tile collision, coins, patrolling enemies (turn around at edges/walls), score HUD, and possibly camera scrolling. Keep it complete but reasonably concise.

Write it carefully: tile map as a string, tile size 32, camera, collision resolution with per-axis separation, coins collected by overlap detection, enemies patrol with gravity and turn around at walls/edges, stomp enemies to defeat them, score HUD, win/respawn.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center;}
  canvas{background:#87ceeb;box-shadow:0 0 20px #000;border-radius:4px;}
</style>
</head>
<body>
<canvas id="game" width="800" height="480"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const TILE = 32;
const GRAVITY = 0.5;
const MAX_FALL = 12;

// Legend: # ground, = platform, o coin, E enemy, P player spawn, . empty
const MAP = [
"................................................................",
"................................................................",
"................................................................",
"..........o.o.o................................................",
".........======.............o.o.o...............................",
"...................o............................................",
".......o.o.........====..........o.o................o.o.o......",
"......=====.....................=====..........=====...........",
".....................o..................o......................",
"..................======..............=====....................",
"............o.................................o.o.o.............",
"...........=====.....E..................E...=======............",
".......P.....................................................X..",
"##############..####################..#################..#######",
"##############..####################..#################..#######"
];

const COLS = MAP[0].length, ROWS = MAP.length;
const W = COLS * TILE, H = ROWS * TILE;

let tiles, coins, enemies, player, camera, score, totalCoins, gameState, messageTimer;

function tileAt(cx, cy) {
  if (cx < 0 || cx >= COLS) return "#";
  if (cy < 0 || cy >= ROWS) return ".";
  return tiles[cy][cx];
}
function solidAt(cx, cy) {
  const t = tileAt(cx, cy);
  return t === "#" || t === "=";
}

function makeEntity(x, y, w, h) {
  return { x, y, w, h, vx: 0, vy: 0, onGround: false };
}

function reset() {
  tiles = [];
  coins = [];
  enemies = [];
  totalCoins = 0;
  score = 0;
  gameState = "play";
  messageTimer = 0;

  for (let r = 0; r < ROWS; r++) {
    const row = [];
    for (let c = 0; c < COLS; c++) {
      const ch = MAP[r][c];
      const x = c * TILE, y = r * TILE;
      if (ch === "o") { coins.push({ x: x + 8, y: y + 8, w: 16, h: 16, got: false, bob: Math.random() * Math.PI * 2 }); totalCoins++; }
      else if (ch === "E") { enemies.push(Object.assign(makeEntity(x + 2, y + 2, 28, 28), { dir: Math.random() < 0.5 ? -1 : 1, dead: false, deadTimer: 0 })); }
      else if (ch === "P") { player = Object.assign(makeEntity(x, y + TILE - 44, 24, 44), { facing: 1, coyote: 0, jumpBuffer: 0, invuln: 0 }); }
      else if (ch !== "X") row.push(ch);
    }
    tiles.push(row);
  }
  camera = { x: 0, y: 0 };
}

// ---------- Input ----------
const keys = {};
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Space"].includes(e.code)) e.preventDefault();
  if (e.code === "ArrowUp" || e.code === "Space" || e.code === "KeyW") player.jumpBuffer = 8;
  if (e.code === "KeyR") reset();
});
addEventListener("keyup", e => keys[e.code] = false);

// ---------- Physics / collision ----------
function moveEntity(ent) {
  // Horizontal
  ent.x += ent.vx;
  let left = Math.floor(ent.x / TILE);
  let right = Math.floor((ent.x + ent.w - 0.01) / TILE);
  let top = Math.floor((ent.y + 1) / TILE);
  let bottom = Math.floor((ent.y + ent.h - 1) / TILE);
  if (ent.vx > 0) {
    for (let cy = top; cy <= bottom; cy++)
      if (solidAt(right, cy)) { ent.x = right * TILE - ent.w; ent.vx = 0; break; }
  } else if (ent.vx < 0) {
    for (let cy = top; cy <= bottom; cy++)
      if (solidAt(left, cy)) { ent.x = (left + 1) * TILE; ent.vx = 0; break; }
  }
  // Vertical
  ent.y += ent.vy;
  ent.onGround = false;
  left = Math.floor((ent.x + 1) / TILE);
  right = Math.floor((ent.x + ent.w - 1) / TILE);
  top = Math.floor(ent.y / TILE);
  bottom = Math.floor((ent.y + ent.h - 0.01) / TILE);
  if (ent.vy > 0) {
    for (let cx = left; cx <= right; cx++)
      if (solidAt(cx, bottom)) { ent.y = bottom * TILE - ent.h; ent.vy = 0; ent.onGround = true; break; }
  } else if (ent.vy < 0) {
    for (let cx = left; cx <= right; cx++)
      if (solidAt(cx, top)) { ent.y = (top + 1) * TILE; ent.vy = 0; break; }
  }
}

function overlap(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

// ---------- Update ----------
function update() {
  if (gameState !== "play") {
    if (keys.KeyR) reset();
    return;
  }

  // Player control
  const accel = 0.5, friction = 0.82, maxSpeed = 4.2;
  let move = 0;
  if (keys.ArrowLeft || keys.KeyA) move -= 1;
  if (keys.ArrowRight || keys.KeyD) move += 1;

  if (move !== 0) {
    player.vx += accel * move;
    player.facing = move;
    if (player.vx > maxSpeed) player.vx = maxSpeed;
    if (player.vx < -maxSpeed) player.vx = -maxSpeed;
  } else {
    player.vx *= friction;
    if (Math.abs(player.vx) < 0.05) player.vx = 0;
  }

  // Gravity
  player.vy += GRAVITY;
  if (player.vy > MAX_FALL) player.vy = MAX_FALL;

  // Coyote time & jump buffer
  if (player.onGround) player.coyote = 6; else if (player.coyote > 0) player.coyote--;
  if (player.jumpBuffer > 0) player.jumpBuffer--;
  if (player.jumpBuffer > 0 && player.coyote > 0) {
    player.vy = -10.5;
    player.coyote = 0;
    player.jumpBuffer = 0;
  }
  // Variable jump height
  if (!(keys.ArrowUp || keys.Space || keys.KeyW) && player.vy < -4) player.vy = -4;

  moveEntity(player);
  if (player.invuln > 0) player.invuln--;

  // Fell off world
  if (player.y > H + 100) {
    score = Math.max(0, score - 50);
    resetKeepScore();
    return;
  }

  // Coins
  for (const c of coins) {
    if (!c.got && overlap(player, c)) {
      c.got = true;
      score += 10;
    }
  }

  // Enemies
  for (const e of enemies) {
    if (e.dead) { e.deadTimer--; continue; }
    e.vy += GRAVITY;
    if (e.vy > MAX_FALL) e.vy = MAX_FALL;
    e.vx = e.dir * 1.2;
    const oldX = e.x;
    moveEntity(e);
    if (e.x === oldX) e.dir *= -1; // hit wall

    // Edge detection: check tile ahead-below
    const aheadX = e.dir > 0 ? e.x + e.w + 2 : e.x - 2;
    const footY = e.y + e.h + 4;
    if (e.onGround && !solidAt(Math.floor(aheadX / TILE), Math.floor(footY / TILE))) {
      e.dir *= -1;
    }

    // Player collision
    if (overlap(player, e)) {
      const stomp = player.vy > 0 && (player.y + player.h - e.y) < 14;
      if (stomp) {
        e.dead = true;
        e.deadTimer = 30;
        score += 25;
        player.vy = -7; // bounce
      } else if (player.invuln === 0) {
        player.invuln = 60;
        score = Math.max(0, score - 10);
        player.vx = (player.x < e.x ? -1 : 1) * 5;
        player.vy = -5;
      }
    }
  }

  // Win check: all coins collected
  if (coins.every(c => c.got)) {
    gameState = "win";
    messageTimer = 0;
  }

  // Camera
  const targetX = player.x + player.w / 2 - canvas.width / 2;
  const targetY = player.y + player.h / 2 - canvas.height / 2;
  camera.x += (targetX - camera.x) * 0.1;
  camera.y += (targetY - camera.y) * 0.1;
  camera.x = Math.max(0, Math.min(W - canvas.width, camera.x));
  camera.y = Math.max(0, Math.min(H - canvas.height, camera.y));
}

function resetKeepScore() {
  const s = score;
  reset();
  score = s;
  camera.x = Math.max(0, player.x - canvas.width / 2);
}

// ---------- Render ----------
function drawTiles() {
  const c0 = Math.floor(camera.x / TILE), c1 = Math.ceil((camera.x + canvas.width) / TILE);
  const r0 = Math.floor(camera.y / TILE), r1 = Math.ceil((camera.y + canvas.height) / TILE);
  for (let r = r0; r <= r1; r++) {
    for (let c = c0; c <= c1; c++) {
      const t = tileAt(c, r);
      if (t === "#") {
        ctx.fillStyle = "#6b4a2b";
        ctx.fillRect(c * TILE, r * TILE, TILE, TILE);
        if (!solidAt(c, r - 1)) {
          ctx.fillStyle = "#3f9b3f";
          ctx.fillRect(c * TILE, r * TILE, TILE, 8);
        }
        ctx.strokeStyle = "rgba(0,0,0,0.15)";
        ctx.strokeRect(c * TILE + 0.5, r * TILE + 0.5, TILE - 1, TILE - 1);
      } else if (t === "=") {
        ctx.fillStyle = "#a0722d";
        ctx.fillRect(c * TILE, r * TILE, TILE, TILE);
        ctx.fillStyle
````

### code run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 3000 · time: 26.74s · 112.2 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (271 chars)</summary>

````text
The user is asking for a complete single-file HTML5 canvas platformer. Output code only. Let's write a solid implementation: tile map, AABB collision detection, coins, patrolling enemies, HUD, acceleration/friction, jump with gravity, and camera if needed. Keep it clean.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Canvas Platformer</title>
<style>
  html, body { margin: 0; height: 100%; background: #111; display: flex; align-items: center; justify-content: center; }
  canvas { background: #87ceeb; image-rendering: pixelated; box-shadow: 0 0 30px rgba(0,0,0,.6); }
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

// ---------- Constants ----------
const TILE = 32;
const GRAVITY = 0.55;
const MAX_FALL = 12;
const ACCEL = 0.6;
const FRICTION = 0.82;
const AIR_FRICTION = 0.96;
const MAX_SPEED = 4.5;
const JUMP_VEL = -11.5;

// ---------- Level ----------
// # ground/platform, C coin, E enemy, P player spawn
const LEVEL = [
"                                                                                ",
"                                                                                ",
"                                                                                ",
"            C C C                                              C  C            ",
"           #######                                             ######          ",
"          C                C          C C C                                   P",
"                    C     ###         ######          C C                    ##",
"  P             C  ###              C             C  ####              C      ",
" ####         #####        C       ###            ####        C      ###       ",
"      C                     ###                                          C     ",
"     ###  E                    E        C C        E                   ####    ",
" ###### #####   ####     #########   ########  ########     ####    C          ",
"                                C  C                                  C  C     ",
" ######  ######  #######   #######   #######  #######   ########   ########    ",
" ######  ######  #######   #######   #######  #######   ########   ########    ",
"######  ######  ########   #######   #######  #######   ########   ########    ",
"######  ######  ########   #######   #######  #######   ########   ########    "
];

const ROWS = LEVEL.length;
const COLS = LEVEL[0].length;
const WORLD_W = COLS * TILE;
const WORLD_H = ROWS * TILE;

const solid = (cx, cy) =>
  cx < 0 || cx >= COLS || cy < 0 || cy >= ROWS ? true : LEVEL[cy][cx] === "#";

// ---------- Entities ----------
const coins = [];
const enemies = [];
let player = null;

function buildLevel() {
  coins.length = 0;
  enemies.length = 0;
  for (let y = 0; y < ROWS; y++) {
    for (let x = 0; x < COLS; x++) {
      const ch = LEVEL[y][x];
      if (ch === "C") coins.push({ x: x * TILE + 8, y: y * TILE + 8, w: 16, h: 16, taken: false, phase: Math.random() * Math.PI * 2 });
      else if (ch === "E") enemies.push({ x: x * TILE, y: y * TILE + TILE - 24, w: 28, h: 24, vx: 1.2, dir: 1 });
      else if (ch === "P") player = { x: x * TILE + 4, y: y * TILE, w: 22, h: 28, vx: 0, vy: 0, onGround: false, facing: 1 };
    }
  }
  if (!player) player = { x: 64, y: 64, w: 22, h: 28, vx: 0, vy: 0, onGround: false, facing: 1 };
}

// ---------- Input ----------
const keys = {};
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","Space","KeyW","KeyS"].includes(e.code)) e.preventDefault();
});
addEventListener("keyup", e => keys[e.code] = false);

// ---------- Collision helpers ----------
function moveAndCollide(ent) {
  ent.onGround = false;

  // Horizontal
  ent.x += ent.vx;
  let left = Math.floor(ent.x / TILE);
  let right = Math.floor((ent.x + ent.w - 0.01) / TILE);
  let top = Math.floor(ent.y / TILE);
  let bottom = Math.floor((ent.y + ent.h - 0.01) / TILE);
  for (let cy = top; cy <= bottom; cy++) {
    if (ent.vx > 0 && solid(right, cy)) { ent.x = right * TILE - ent.w; ent.vx = 0; break; }
    if (ent.vx < 0 && solid(left, cy)) { ent.x = (left + 1) * TILE; ent.vx = 0; break; }
  }

  // Vertical
  ent.y += ent.vy;
  left = Math.floor(ent.x / TILE);
  right = Math.floor((ent.x + ent.w - 0.01) / TILE);
  top = Math.floor(ent.y / TILE);
  bottom = Math.floor((ent.y + ent.h - 0.01) / TILE);
  for (let cx = left; cx <= right; cx++) {
    if (ent.vy > 0 && solid(cx, bottom)) { ent.y = bottom * TILE - ent.h; ent.vy = 0; ent.onGround = true; break; }
    if (ent.vy < 0 && solid(cx, top)) { ent.y = (top + 1) * TILE; ent.vy = 0; break; }
  }

  // World bounds
  if (ent.x < 0) { ent.x = 0; ent.vx = 0; }
  if (ent.x + ent.w > WORLD_W) { ent.x = WORLD_W - ent.w; ent.vx = 0; }
}

function overlaps(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

// ---------- Game state ----------
let score = 0;
let lives = 3;
let camX = 0, camY = 0;
let gameOver = false;
let won = false;
let time = 0;

function resetPositions() {
  buildLevel();
  coins.forEach(c => c.taken = false);
}

function respawn() {
  lives--;
  if (lives <= 0) { gameOver = true; return; }
  buildLevel();
}

buildLevel();

// ---------- Update ----------
function update() {
  time += 1 / 60;
  if (gameOver || won) {
    if (keys["KeyR"]) { score = 0; lives = 3; gameOver = false; won = false; buildLevel(); }
    return;
  }

  // Player input / acceleration
  const left = keys["ArrowLeft"] || keys["KeyA"];
  const right = keys["ArrowRight"] || keys["KeyD"];
  const jump = keys["ArrowUp"] || keys["Space"] || keys["KeyW"];

  if (left)  { player.vx -= ACCEL; player.facing = -1; }
  if (right) { player.vx += ACCEL; player.facing = 1; }
  if (!left && !right) player.vx *= player.onGround ? FRICTION : AIR_FRICTION;
  player.vx = Math.max(-MAX_SPEED, Math.min(MAX_SPEED, player.vx));
  if (Math.abs(player.vx) < 0.05 && !left && !right) player.vx = 0;

  if (jump && player.onGround) { player.vy = JUMP_VEL; player.onGround = false; }
  // Variable jump height: cut jump short when button released
  if (!jump && player.vy < -4) player.vy = -4;

  player.vy += GRAVITY;
  if (player.vy > MAX_FALL) player.vy = MAX_FALL;

  moveAndCollide(player);

  // Fell off world
  if (player.y > WORLD_H + 100) { respawn(); return; }

  // Coins
  for (const c of coins) {
    if (!c.taken && overlaps(player, c)) { c.taken = true; score += 10; }
  }

  // Enemies patrol
  for (const e of enemies) {
    e.vx = e.dir * 1.2;
    e.vy = GRAVITY;
    moveAndCollide(e);

    // Turn at walls or ledge edges
    const aheadX = e.dir > 0 ? e.x + e.w + 2 : e.x - 2;
    const footY = e.y + e.h + 4;
    const aheadTile = solid(Math.floor(aheadX / TILE), Math.floor((e.y + e.h / 2) / TILE));
    const groundAhead = solid(Math.floor(aheadX / TILE), Math.floor(footY / TILE));
    if (aheadTile || !groundAhead) e.dir *= -1;

    // Player interaction
    if (overlaps(player, e)) {
      if (player.vy > 0 && player.y + player.h - e.y < 14) {
        // Stomp
        e.dead = true;
        player.vy = -7;
        score += 25;
      } else {
        respawn();
        return;
      }
    }
  }
  for (let i = enemies.length - 1; i >= 0; i--) if (enemies[i].dead) enemies.splice(i, 1);

  // Win when all coins collected
  if (coins.every(c => c.taken)) won = true;

  // Camera
  const targetX = player.x + player.w / 2 - canvas.width / 2;
  const targetY = player.y + player.h / 2 - canvas.height / 2;
  camX += (targetX - camX) * 0.1;
  camY += (targetY - camY) * 0.1;
  camX = Math.max(0, Math.min(WORLD_W - canvas.width, camX));
  camY = Math.max(0, Math.min(WORLD_H - canvas.height, camY));
}

// ---------- Render ----------
function drawTiles() {
  const startX = Math.max(0, Math.floor(camX / TILE));
  const endX = Math.min(COLS - 1, Math.ceil((camX + canvas.width) / TILE));
  const startY = Math.max(0, Math.floor(camY / TILE));
  const endY = Math.min(ROWS - 1, Math.ceil((camY + canvas.height) / TILE));

  for (let cy = startY; cy <= endY; cy++) {
    for (let cx = startX; cx <= endX; cx++) {
      if (LEVEL[cy][cx] !== "#") continue;
      const px = cx * TILE - camX, py = cy * TILE - camY;
      ctx.fillStyle = "#8b5a2b";
      ctx.fillRect(px, py, TILE, TILE);
      if (!solid(cx, cy - 1)) { // grass cap only if open above
        ctx.fillStyle = "#3fa34d";
        ctx.fillRect(px, py, TILE, 8);
        ctx.fillStyle = "#2e7d3a";
        ctx.fillRect(px, py + 8, TILE, 3);
      }
      ctx.strokeStyle = "rgba(0,0,0,0.15)";
      ctx.strokeRect(px + 0.5, py + 0.5, TILE - 1, TILE - 1);
    }
  }
}

function drawCoins() {
  for (const c of coins) {
    if (c.taken) continue;
    const bob = Math.sin(time * 4 + c.phase) * 3;
    const cx = c.x + c.w / 2 - camX;
    const cy = c.y + c.h / 2 - camY + bob;
    const squeeze = Math.abs(Math.cos(time * 3 + c.phase)); // spin effect
    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(Math.max(0.2, squeeze), 1);
    ctx.fillStyle = "#ffd700";
    ctx.beginPath();
````

### prose run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 3000 · time: 32.43s · 92.5 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (8141 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook for a mid-size company's SOC. They want headings and bullet points, covering: detection signals, triage, containment, eradication, recovery, evidence handling, and communication.

Let me write a comprehensive, practical playbook. I should make it operationally useful — severity classifications, roles, timelines, specific commands/artifacts, decision points, checklists. Mid-size company means ~500-5000 employees, probably a small SOC (3-10 analysts), limited tooling, maybe EDR + SIEM, some MDR. Should include things like:

- Purpose/scope
- Roles and responsibilities (IC, comms lead, tech lead, scribe, legal, vendor)
- Severity/priority matrix (SEV1/SEV2/SEV3) with ransomware-specific definitions
- Phase 0: Readiness/prerequisites (this is valuable — backups, immutable storage, EDR coverage, runbooks, contacts, decryption tools, tabletop)
- Phase 1: Detection signals — technical indicators, EDR alerts, SIEM detections, user reports, backup failures, honeypots, network anomalies, encryption I/O spikes, shadow copies deletion, mass file renames, suspicious processes (vssadmin, wbadmin, bcdedit, cipher, dsrm password), SMB enumeration, RDP brute force, VPN logins from odd geo, Kerberos/DC anomalies, DNS beaconing, data staging, canary files/sharepoint honey tokens, backup job failures, EDR going offline (tampering), GPO changes, AD account anomalies. Include a table of detection sources and what to look for. Also mention false positives.
- Phase 2: Triage & initial assessment — first 15/30/60 minutes, key questions (is it active encryption or already done? which variant? single host vs domain? is DC affected? are backups intact? is data exfiltrated?), scoping, declaring an incident, opening a bridge, timeline reconstruction, variant identification (ransom note, file extension, encryption patterns), double extortion assessment. Include a triage questionnaire and a scope worksheet.
- Phase 3: Containment — short-term (isolate, don't power off, network containment strategies, AD-aware containment, DC handling, disable accounts, block, EDR network containment, VLAN isolation, disable SMB where possible, kill RDP), decision tree: what to do when DC is encrypted, when hypervisor/backup infra is at risk, when OT/ICS is involved. Long-term containment (segmentation, cred resets, GPO lockdown, disable legacy protocols). Note "don't shut down" nuance (memory volatility, bitlocker keys, some ransomware resumes).
- Phase 4: Eradication — persistence hunting, cleaning vs rebuilding, credential reset ordering, AD/DC rebuild considerations (KB5028614 / DCSync / krbtm ticket issue), Kerberos KRBTGT double reset, service accounts, third-party app creds, API keys, backup infra cleanup, patching the entry vector, MFA, EDR policy tuning, remove attacker tooling, sweep across fleet, hunting queries.
- Phase 5: Recovery — restore sequencing/dependency map, restore validation, snapshot vs restore, incremental restore, staged restore with monitoring, business prioritization (RTO/RPO), performance degradation mode, DNS/email/line-of-business, endpoint validation, user acceptance, phased reconnection to network, backup hardening before returning to normal, monitoring window, "recovery exit criteria."
- Phase 6: Evidence handling — what to collect per platform, chain of custody form, imaging, log retention windows (EDR 30 days, syslog 7-90 days), volatile data before reboot, ransom note, memory capture, encryption sample files for decryptor tools (ID Ransomware, TrendMicro decryptor), hash values, timestamps, preserving the attacker's artifacts, legal hold, privacy/GDPR considerations for exfiltration, storing evidence (WORM), retention schedule, vendor/NDA/forensics firm engagement.
- Phase 7: Communication — comms matrix (who, what, when, channel), executive briefings cadence, IC-approved single voice, Ransom decision framework, board updates, customer/user comms, internal all-hands, external comms (customers, partners, regulators, cyber insurance, law enforcement, PR), status templates, media holding statement, notification clocks (72h GDPR, state breach laws, contract SLAs), insurance notification early (panel counsel, forensics), ransom payment considerations, negotiation cadence.
- Phase 8: Post-incident — lessons learned, metrics/KPIs, roadmap, detection engineering backlog, tabletop cadence.
- Appendices: quick reference commands, contact tree, severity matrix, ransom note triage, common variant cheat sheet, decision trees, checklists, KPI definitions, glossary.

Also include: playbook governance (maintenance, review cadence), and "runbook triggers."

I should be careful about length — "detailed" is requested, so long is fine, but keep it scannable with bullets. Use markdown headings and bullets, plus a few tables where they add value.

Let me include specific technical details:
- Commands: vssadmin delete shadows /all /quiet, wmic shadowcopy delete, bcdedit /set {default} recoveryenabled No, wbadmin delete catalog, cipher /w, dsrm password, wevtutil, Get-WinEvent, etc.
- File extensions: .locked, .akira, .play, .rhyskidd, . Conti, .blackcat, .royans, .phantom, .81, .trap, .medusa, .quantum, .hunt, .cl0p (exfil), .worldwides, .mallox, .forcod, .safe
- Ransom note names: RESTORE_FILES.txt, _readme.txt, !!!_RECOVER_!!!.txt, Restore-Files.txt, FILES.txt, read-me.txt, DECRYPT-ALL.txt, Your-Data.jpg
- Log sources: Sysmon EFP (Event 11), 4688 process creation, 4624 logon types 3/10, 5140/5145 SMB, 4768/4769 Kerberos, 4672, 1102 log cleared, 4720/4726 account creation, 7045 service install, 4698 scheduled task, 5136, DC: 4662 for DCSync-ish, DNS 22, firewall, VPN, M365 (Entra ID sign-in logs, unified audit log), MDE alerts, EDR network containment.
- Detection thresholds: file rename/modify rate, unique file extensions per host, entropy, IO write volume, shadow copy deletion, canary share access.
- Backup: 3-2-1-1-0, immutable/offline, backup infra creds separate, snapshot integrity checks, restore tests, backup agent ransomware detection.
- AD recovery nuance: DC restore from backup vs rebuild; USN rollback; krbtm; MS patch for tombstone reanimation; DCSync detection via 4662 GUID 1131f6aa-9c07-11d1-f79f-00c04fc2dcd2 (Replicating Directory Changes) and 1131f6ad.
- KRBTGT reset twice, 24h+ apart (actually one password age + replication).
- BitLocker keys in AD/Entra.
- Encryption of backups: check backup for encryption (encrypted-at-rest but not encrypted-in-place by attacker if offline).
- Ransom payment: wallet check, decryptor availability, data volume, sanctions, crypto volatility, proof-of-decryption.
- Metrics: MTTD, MTTC, MTTR, dwell time, % EDR coverage, restore success rate, backup success rate.

Also include a "first 60 minutes" checklist which is very practical.

Roles for mid-size: SOC analyst (L1/L2), IR lead/IC, IT ops lead, AD/identity admin, network admin, backup/storage admin, app/LOB owner, comms, legal, privacy, procurement, finance/AP (ransom payment), CISO, executive sponsor, external: IR firm, MSP/MSSP, insurer, legal counsel, forensics, PR firm, decryption tool vendor, negotiator.

Let me write it well-organized. I'll aim for a thorough but readable document. Use tables sparingly but effectively (severity matrix, comms matrix, detection signal table).

I'll write it now.

Structure:
1. Document control / how to use
2. Scope & assumptions
3. Roles & responsibilities (RACI-ish)
4. Severity classification & activation
5. Phase 0 — Readiness prerequisites (pre-incident)
6. Phase 1 — Detection signals
7. Phase 2 — Triage & scoping (first 60 min)
8. Phase 3 — Containment
9. Phase 4 — Eradication
10. Phase 5 — Recovery
11. Phase 6 — Evidence handling & chain of custody
12. Phase 7 — Communication & stakeholder management
13. Phase 8 — Closure & post-incident
14. Appendices: A quick-reference commands, B variant cheat sheet, C ransom payment decision framework, D checklists (containment sign-off, recovery sign-off), E KPIs, F contact tree template, G playbook maintenance.

Let me be detailed but not bloated in each bullet.

I'll write it.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook
**Owner:** SOC Manager / CISO · **Version:** 1.0 · **Review cadence:** Quarterly, or after any SEV1/SEV2 and after every restore test

---

## 1. Purpose & Scope

**Purpose:** Provide the SOC and extended incident response (IR) team a single, repeatable procedure for detecting, scoping, containing, eradicating, recovering from, and learning from ransomware and ransomware-like events (encryption, data exfiltration/extortion, or encryption-only "wiper" events).

**In scope:**
- Windows/Linux/macOS endpoints, servers, virtualization hosts
- Active Directory / Entra ID (identity) — including domain controllers
- File shares, NAS/SAN, collaboration platforms (SharePoint/OneDrive, M365, Google Workspace)
- Business applications (ERP, CRM, EHR, LOB), databases, integration/middleware
- Backup & recovery infrastructure (the crown jewels of this playbook)
- Network/edge devices, VPN, remote access, SaaS dependencies
- OT/ICS, IoT, medical/industrial devices (see §9.6 for reduced-agent handling)

**Out of scope (handled by adjacent playbooks, but referenced here):**
- Email-only phishing, business email compromise, cloud misconfiguration, DDoS, insider deletion, supply-chain patch failures.

**Guiding principles:**
- **Confirm before you panic; scope before you act.** Encryption is a symptom; the entry point and blast radius are the incident.
- **Assume active encryption until proven otherwise.** Time-to-isolate matters in hours, not days.
- **Assume identity is compromised.** Ransomware is a credential-and-access event more often than a malware event.
- **Preserve, then remediate.** Never let eradication destroy evidence.
- **Backups are a hypothesis until a restore is proven.** Validate before promising an RTO.
- **One voice.** All external statements route through the Communications Lead and are IC-approved.

---

## 2. Roles & Responsibilities

| Role | Who | Key responsibilities |
|---|---|---|
| **Incident Commander (IC)** | IR Lead / SOC Manager (escalates to CISO for SEV1) | Owns decisions, severity, scope, containment/recovery sign-off, escalation, timeline of record |
| **SOC Shift Lead / Triage Analyst** | L2 analyst | First 60 minutes: validate, classify, notify, open bridge, begin timeline |
| **Tech Lead — Endpoints/Server** | IT Ops / Server Admin | Isolation, EDR actions, rebuild decisions, tooling |
| **Tech Lead — Identity/AD** | AD/Entra Admin | Account & Kerberos hygiene, DC recovery, GPO lockdown, tiered admin model |
| **Tech Lead — Network/Edge** | Network Admin | Segmentation, firewall/VPN controls, egress visibility, DNS controls |
| **Tech Lead — Backup/Storage** | Backup/Storage Admin | Backup integrity validation, restore orchestration, immutability/offline copies |
| **Tech Lead — Apps/LOB** | App Owner / DBA | Dependency mapping, restore validation with business users |
| **Evidence & Forensics Lead** | Senior analyst (or IR firm) | Collection, chain of custody, artifact repository, vendor liaison |
| **Communications Lead** | Corp Comms / PR | Internal & external messaging, exec briefings, holding statements |
| **Legal & Privacy** | In-house counsel / Privacy Officer | Legal hold, breach analysis, notification clocks, privilege, regulator interaction |
| **Finance / Procurement** | Finance Lead | Ransom payment mechanics, insurance claim, vendor POs, AP for crypto/fiat |
| **Executive Sponsor** | CIO/COO/CISO | Business trade-offs, downtime approval, ransom decision |
| **Scribe** | Rotating analyst | Live incident log: timestamps, decisions, actions, owners (non-negotiable on SEV1) |
| **External partners** | IR/forensics firm, MSSP, insurer panel, negotiator, decryption vendor, cloud/backup vendor | Escalated per §4.3 |

**Staffing notes for a mid
````

### prose run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 3000 · time: 33.75s · 88.9 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (12950 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook for a mid-size company's SOC. They want headings and bullet points, covering: detection signals, triage, containment, eradication, recovery, evidence handling, and communication.

Let me write a comprehensive, practical playbook. I should make it genuinely useful — with severity classification, roles, timelines, specific commands/tooling considerations, decision trees, and templates. Mid-size company implies limited resources, maybe 200–2000 employees, some IT team, maybe a small SOC or MSSP, no huge automation budget. Should be realistic about things like backups, domain admin compromise, identity provider, EDR, etc.

Structure:

1. Purpose & Scope
2. Roles & Responsibilities (IC, scribe, comms lead, tech leads, legal, vendor)
3. Severity/Classification model (SEV1-3 or ransomware-specific tiers)
4. Phase 0: Readiness / Prerequisites (so the playbook is actionable) — maybe brief
5. Phase 1: Detection Signals — table of signals across layers (EDR, AV, network, identity, backup, user reports, business signals), with detection engineering notes and false positives
6. Phase 2: Triage & Validation (first 30–60 min) — questions to answer, quick checks, scope determination, encryption confirmation, ransom note, ransomware family ID, initial access vector
7. Phase 3: Containment (short-term & long-term), decision framework — including the "isolate vs. keep running" trade-off, identity containment, backup protection (air-gap/immutability), network segmentation
8. Phase 4: Eradication — scope of clean rebuild, credential resets, persistence hunting, vulnerability remediation, third-party/SaaS, OT/edge cases
9. Phase 5: Recovery — restore sequencing, prioritization, integrity validation, phased reconnection, monitoring for re-encryption, business validation
10. Phase 6: Evidence Handling — chain of custody, what to collect, retention, forensic imaging, legal hold, ransom payment considerations, timeline reconstruction, log retention
11. Phase 7: Communication — internal, exec, board, employees, customers, third parties, regulators (breach notification), comms cadence, templates
12. Phase 8: Post-Incident — lessons learned, metrics, roadmap, detection engineering follow-ups
13. Appendices: command cheat sheet, contact tree, ransom note sample, decision trees, checklists, RACI, metrics/KPIs

I should include concrete details: e.g., specific things to check (shadow copy deletion, vssadmin delete shadows, wbadmin, cipher /w, ransom note names/extensions, encryption extension patterns), identity checks (Golden Ticket, DCSync, AD replication, Entra ID/Purview), backup checks (last restore point, immutability lock, backup infra compromise), and things like "don't restore into a domain that's still compromised."

Also include the tricky bits:
- Ransomware is often a *symptom*; the intrusion may be weeks old — hunt for the initial access.
- Distinguish "encryption event" from "data breach event" (exfiltration + encryption = double extortion) — drives breach notification.
- Live response vs. forensics: don't pull the drive on a live encrypted machine without imaging; but many mid-size companies will just rebuild.
- Backup server is a prime target — check backup infrastructure first.
- Third-party/managed service providers (MSP access accounts are a common vector).
- OT/ICS and non-Windows environments.
- Ransom payment decision: decryption tool vs. key, data value assessment, sanctions/payment logistics, insurance requirements.

Length: this should be detailed but well organized. Use headings, bullets, tables where useful. Markdown is appropriate here. Maybe ~2000-3000 words. Let's aim for thorough but scannable. I'll use tables for detection signals and communication matrix, and checklists.

Let me be careful about formatting: headings (##, ###), bullets, some tables, bold for key terms. Avoid excessive nesting.

I'll write it now.

Let me include time-based SLAs (T+0 to T+15min etc.) which makes it a real playbook.

Also include a "kill switch"/escalation criteria.

Let me draft.

Detection signals — organize by source:
- Endpoint/EDR: mass file writes with high entropy, many file extensions created rapidly, `.locked`/`.crypt`/random extensions, vssadmin/wbadmin/cipher/bcdedit process spawns, `dllhost.exe`/`explorer.exe` spawning `cmd.exe`, rundll32 loading unusual DLLs, LSASS access, PsExec/SMB writes, `psexesvc`, `net1.exe`, `vssadmin delete shadows /all /quiet`, `wmic`, `nltest /dclist`, `dsquery`, `Get-ADUser`, SharpHound, AdFind, mass file deletes, `icacls` changes, shadow copy deletion, ransom note file creation, unusual scheduled tasks/services, `mshta`, `wscript`, `certutil`, `bitsadmin`, `curl` downloads, `psexec`, SMB share enumeration, Office apps spawning scripting engines, mass rename operations, file entropy.
- Network: SMB traffic spikes east-west, large outbound transfers (exfil), unusual RDP, VPN logins from new geo/IPs, DNS beaconing, port 445 lateral, RDP brute force, new listening ports, firewall/VPN logs for unknown accounts, Cobalt Strike-ish beaconing, Kerberos anomalies.
- Identity/AD: new domain admin accounts, accounts added to privileged groups, DCSync (replication rights abuse), Kerberoasting/TGT anomalies, Golden/Silver ticket (long-lived TGTs, RC4 encryption), unusual logon patterns (type 3, type 10), old disabled accounts being enabled, password resets bursts, MFA fatigue, conditional access changes, service principal / app consent grants in Entra, federated identity provider compromise, MSP accounts.
- Backup/Storage: missing/failed jobs, backup server reachable/agent stopped, immutable repository lock failures, snapshot deletions, backup proxy compromise, storage snapshots pruned, agent uninstalled, "no restore point since X."
- Human/business: helpdesk ticket spikes ("my files have weird names"), users locked out, apps returning errors, remote workers reporting VPN issues, branch/OT alarms, customer complaints, invoice/payment fraud, "we got an email from the CEO."
- Threat intel: ransomware family in intel feeds, IP/domain IOCs, same family hitting peers, CVE exploitation of exposed edge devices (VPN, VDI, file transfer, MFA-adjacent).

Triage: 
- Confirm it's ransomware vs. other mass file change (e.g., backup job, sync tool, DLP, migration, AV quarantine, misconfigured script).
- Determine: encryption confirmed? Which systems? Data volume? Is it still encrypting? Is exfil suspected? Is AD/identity affected? Are backups intact and reachable? Is it in-scope for breach notification?
- Severity tiers: SEV-Critical (AD + prod + backups threatened, or OT/clinical down), SEV-High, SEV-Medium (single workgroup), SEV-Low (sandboxed/contained).
- Declare incident, open incident bridge, assign IC, start timeline/scratchpad, begin evidence capture.
- Family ID from note/extension/EDR telemetry; check for known decryptors (e.g., older families with cracks: Stop/DjVu, some LockBit/BlackCat leaks), but treat decryptors as bonus.
- Time of first encryption vs. time of detection — reconstruct dwell time.

Containment:
- Golden rule: contain before you clean; but preserve volatile evidence.
- Decision: isolate vs. shut down vs. keep running. Isolate = EDR network containment, VLAN quarantine, disable NIC, pull cable; shut down = lose memory but stop encryption; keep running only for critical validated systems.
- Order of operations: (1) protect backups & backup infra, (2) contain identity, (3) segment affected hosts, (4) close the internet-facing door, (5) stop the spread.
- Specific actions: disable/rotate accounts, reset KRBTGT twice (if within 20 days / ticket age concerns), reset DSRM password, disable stale accounts, revoke MSP access, block attacker IP, disable exposed service, force sign-out of sessions, revoke refresh tokens, disable legacy auth, block C2 domains/proxies, disable SMBv1, restrict inbound RDP, put firewall in deny-by-default for the segment.
- Backup protection: disconnect backup server from domain/network, verify immutability lock, take a new backup of the *clean* state before restoring, snapshot the backup repo, verify offline copy.
- Communication of containment: "what's down, what's read-only, what's manual workaround."

Eradication:
- Root cause + scope: initial access vector, malware family, persistence, lateral movement, credential exposure.
- Rebuild vs. clean: prefer rebuild for domain-joined servers/workstations with confirmed compromise; clean only for isolated single hosts with good telemetry.
- Credential hygiene: full reset order (users → service accounts → admins → KRBTGT ×2 → DSRM → local admin password solution/LAPS), check for hidden accounts and SID history, check for AD replication anomalies (lurking malware), check for GPO changes, check for new forest trusts, check for schema changes.
- Hunt: 30–90 day lookback across EDR/network/identity, TTP-based hunting (LOLBins, scheduled tasks, WMI subscriptions, run keys, services, DLL side-loading, startup folders, RDP cache, `Amcache`, `Prefetch`, ` ShimCache`, `SRUM`, `MFT`/`$UsnJrnl`).
- Patch/close the vector: exposed VPN, unpatched edge appliance, phishing, MSP, third-party integration, unmanaged device.
- Verify clean: EDR on all endpoints, no new detections 48–72h, baseline metrics, config drift check.
- Third-party/SaaS: check vendor incidents, API tokens, OAuth grants, integration keys.

Recovery:
- Restore sequencing: identity/AD → network/security infra → file servers/data → apps → endpoints → users → internet services. Actually typical order: core infra (DNS, AD, PKI, cert), then data tier, then app tier, then endpoints.
- Pre-restore validation: clean build, patched, EDR agent installed, AV/signatures, known-good config, restore test on a sample.
- Restore verification: file counts, hash sampling, app-level integrity, database consistency, spot-check by business users.
- Phased reconnection: pilot group → department → enterprise; watch for re-encryption; keep segmentation; monitor for 7–14 days.
- Handle: duplicate data from pre-encryption backups, reconcile records changed since the encryption point (business gap analysis), manual re-entry, "recovery point objective" gap.
- Ransom decision & decryption: evaluate decryptor availability, key quality, test decrypt on subset, negotiate, payment logistics, sanctions, insurance carve-out, data-only payment, don't trust "we'll delete the data" claims.
- Exit criteria / demobilization.

Evidence handling:
- Chain of custody form, custody log, hash manifests (SHA-256), labeling convention, storage location, access control, retention period.
- What to collect: EDR alerts + full process trees + quarantine, memory images (if VM snapshot/live response possible), disk images or at least the affected volumes, ransom notes, event logs (Security, System, Sysmon, PowerShell, WinRM, Defender, File server audit), netflow, firewall/VPN/proxy/DNS logs, AD/IdP logs, hypervisor snapshots, backup catalogs & job logs, ransom note + attacker comms (email, ransom portal), screenshots of encrypted state, USN journal/MFT for timeline.
- Volatile-first ordering: memory → network state → logs → disk.
- VM handling: take snapshot before any change, but note snapshot ≠ full forensic image; capture memory.
- Legal: hold notice, privilege (attorney-directed forensics), breach notification triggers, regulator clocks (72h GDPR etc.), cyber insurance notification requirement (often "as soon as practicable"), possible law enforcement engagement.
- Retention: 1 year minimum for incidents, longer for legal; log pipeline sizing.
- Sensitive evidence: PII in the exfil set, encrypted evidence archives with key management.

Communication:
- Comms roles: IC owns decisions, comms lead drafts, exec sponsor approves, single source of truth doc.
- Cadence: exec updates every 2–4h during containment, all-hands daily, status page updates hourly, stakeholder briefings daily.
- Audience matrix table: exec/board, employees, customers, partners/vendors, regulators, insurers, law enforcement, MSP, press, IT staff.
- Message discipline: avoid "encrypted" vs "ransomware" vs "hack" nuance? Actually be honest; avoid promising "no data stolen" until validated; avoid ransom amount until decided; don't over-share technical detail to all-staff; single FAQ doc.
- Templates: exec SITREP, all-staff, customer notification, board summary.
- Escalation triggers for board/CEO.

Post-incident:
- Blameless review within 10 business days, timeline, MTTD/MTTC/MTTR, detection gaps, control gaps, roadmap with owners/dates, detection engineering tickets, runbook updates, tabletop schedule, backup restore test cadence, segmentation program, privileged access program.
- Metrics/KPIs.

Appendices:
- Quick-reference command snippets (PowerShell for finding recently modified files, checking shadow copies, listing scheduled tasks, etc.)
- Checklist per phase
- Contact tree
````

</details>

**Output**

````text
(empty)
````

### think run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 3000 · time: 29.22s · 102.7 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (9250 chars)</summary>

````text
We need to write a swept AABB function. Boxes given as (x, y, w, h) — typically x,y is the top-left corner (or center?). Let's assume x,y is the top-left corner, w,h positive extents. In a 2D platformer, y often grows downward, but the math is the same.

Return time of first contact in [0,1] or None. Also should handle initial overlap? Common convention: if already overlapping, return 0.0 (or None?). Let's discuss: I'll return 0.0 if already overlapping (that's the standard "time of first contact" semantics), but mention the option. Actually many implementations return None for no collision within the move. Let's define:

- If boxes overlap at t=0, return 0.0.
- Otherwise compute entry/exit times per axis using the Minkowski expansion approach.

Algorithm:
Expand target by mover's dimensions: treat mover as a point (its top-left corner) and target as expanded box (x - w_mover, y - h_mover, w_mover + w_target, h_mover + h_target). Then ray-cast from mover's position along velocity * t.

For each axis:
- if velocity == 0: if mover's span is inside target's expanded span on that axis → no constraint (t range is (-inf, inf)); else no collision (None).
- else: t1 = (lo - p) / v, t2 = (hi - p) / v where lo, hi are expanded target's bounds; swap if t1 > t2.

t_enter = max(t1x, t1y), t_exit = min(t2x, t2y). If t_enter > t_exit → None. If t_enter < 0 or t_enter > 1 → None (contact outside the move). Clamp: if t_enter < 0 that means overlapping already at t=0 (handled earlier) — actually with the strict non-overlap check earlier, t_enter >= 0 always... hmm, not exactly: if mover overlaps target at t=0, we return 0.0. Otherwise t_enter >= 0. But t_enter could equal 0 with touching edges. Fine.

Also handle t_enter > 1 → None.

Return (t, normal) optionally. The spec says "returning time of first contact in [0,1] or None". So return float or None. But it's useful to also return the normal. I'll return just t as specified, but maybe offer a variant returning normal. Let me keep the main function to spec and mention an optional `with_normal` flag or a separate helper. Simpler: return t or None; then a short note about deriving the normal. Actually let me include an optional parameter `return_normal=False`. Hmm, keep it clean: primary function returns t/None; mention how to get the normal.

Let me write the code carefully.

```python
from typing import Optional, Tuple

Box = Tuple[float, float, float, float]  # x, y, w, h (x,y = top-left corner)

def swept_aabb(mover: Box, velocity: Tuple[float, float], target: Box,
               epsilon: float = 0.0) -> Optional[float]:
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    # Minkowski-sum: grow target by mover's size, shrink mover to a point
    ex, ey = tx - mw, ty - mh      # expanded box lower bounds
    ew, eh = mw + tw, mh + th      # expanded extents

    # already touching/overlapping at t = 0 -> contact now
    if mx < ex + ew and my < ey + eh and mx + mw > ex and my + mh > ey:
        return 0.0

    t_enter_x, t_exit_x = _slab(mx, mw, vx, ex, ew)
    t_enter_y, t_exit_y = _slab(my, mh, vy, ey, eh)
    ...
```

Let me write _slab returning (t_enter, t_exit) with inf/-inf for the no-velocity-inside case, and handle "no overlap on this axis" by returning (inf, -inf)? Careful: for the axis where velocity is 0 and point is outside the slab, there's no collision → return (+inf, -inf) so that t_enter > t_exit.

_slab(p, p_size, v, lo, hi):
- Actually with the point-mover formulation, the mover's point coordinate is mx, and the slab is [ex, ex+ew]. Size of mover doesn't matter for the point. So:

```python
def _slab(p, v, lo, hi):
    if v == 0.0:
        return (-inf, inf) if lo <= p <= hi else (inf, -inf)
    t1 = (lo - p) / v
    t2 = (hi - p) / v
    if t1 > t2:
        t1, t2 = t2, t1
    return (t1, t2)
```

Then:
```python
t_enter = max(tx_enter, ty_enter)
t_exit = min(tx_exit, ty_exit)
if t_enter > t_exit or t_enter < 0.0 or t_enter > 1.0:
    return None
return t_enter
```

Note t_enter < 0 shouldn't happen given overlap check but harmless. Also, if t_enter == t_exit exactly (edge-touching graze), we return it — fine.

Also handle degenerate: velocity (0,0) → t_enter would be... if overlapping, returns 0.0; else one slab is (inf,-inf) → None. Good.

Epsilon: to avoid returning 0.0 for grazing, not needed.

Also mention: with y-down screen coords, nothing changes since the math is axis-independent.

Should also note the "one-sided" case: if the mover is moving away, t_enter will be negative or the exit < enter → None.

Let me also add a normal computation as a bonus, since platformers need it. Provide `swept_aabb_normal` maybe. I'll add a small helper that returns (t, nx, ny). Keep brief explanation.

Also mention typical usage: step mover by t, then slide.

Let me write final answer with brief explanation, code, and a short usage example. Also mention assumptions: x,y = top-left, w,h ≥ 0; if using centers, convert.

Edge case: what about returning None when t_enter > 1 — yes, contact beyond end of movement.

I'll also mention returning 0.0 for initial overlap and how to change it to None if preferred (e.g., `allow_overlap=False` param). Maybe add param `on_overlap: str = "zero"`. Keep simple: add a comment.

Write the code.

```python
from math import inf
from typing import Optional, Tuple

Box = Tuple[float, float, float, float]   # (x, y, w, h); (x, y) = top-left corner


def swept_aabb(mover: Box, velocity: Tuple[float, float], target: Box) -> Optional[float]:
    """Time of first contact in [0, 1], or None if the mover misses the target."""
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    # Minkowski sum: grow the target by the mover's size and treat the mover
    # as a point at its top-left corner.
    gx0, gy0 = tx - mw, ty - mh
    gx1, gy1 = gx0 + mw + tw, gy0 + mh + th

    # Already overlapping (or exactly touching) at t = 0 -> contact happens now.
    if mx < gx1 and my < gy1 and mx + mw > gx0 and my + mh > gy0:
        return 0.0
```

Wait: careful with strict comparisons for overlap. The overlap test uses mover's box vs target's box: mx < tx+tw and mx+mw > tx etc. Using the expanded slab: mx < gx1 and mx + mw > gx0 → mx < tx+tw and mx+mw > tx. Yes correct.

Then slabs.

Full code:

```python
def _slab(p: float, v: float, lo: float, hi: float) -> Tuple[float, float]:
    """Interval of times for which the coordinate p+v*t lies inside [lo, hi]."""
    if v == 0.0:
        return (-inf, inf) if lo <= p <= hi else (inf, -inf)
    t1, t2 = (lo - p) / v, (hi - p) / v
    return (t1, t2) if t1 <= t2 else (t2, t1)
```

Then main. Then normal helper:

```python
def swept_aabb_with_normal(mover, velocity, target):
    ...
```

To compute the normal I need the axis and sign: compare which slab's enter is later, and sign of the velocity.

I'll implement it by inlining rather than duplicating. Let me write a single internal function `_sweep` returning (t, nx, ny) and have swept_aabb wrap it. That's cleaner.

```python
def _sweep(mover, velocity, target):
    ...
    return t, nx, ny  # or None
```

Let's write:

```python
def _sweep(mover, velocity, target):
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    gx0, gy0 = tx - mw, ty - mh
    gx1, gy1 = gx0 + mw + tw, gy0 + mh + th

    if mx < gx1 and my < gy1 and mx + mw > gx0 and my + mh > gy0:
        return 0.0, 0.0, 0.0

    ex, Ex = _slab(mx, vx, gx0, gx1)
    ey, Ey = _slab(my, vy, gy0, gy1)

    t_enter = max(ex, ey)
    t_exit  = min(Ex, Ey)

    if t_enter > t_exit or t_enter < 0.0 or t_enter > 1.0:
        return None

    # normal: the axis whose entry happened last, pointing against the velocity
    if ex > ey:
        nx, ny = (-1.0 if vx > 0 else 1.0), 0.0
    else:
        nx, ny = 0.0, (-1.0 if vy > 0 else 1.0)
    return t_enter, nx, ny
```

Good. Then swept_aabb returns _sweep(...)[0].

Usage example:

```python
t = swept_aabb((0, 0, 32, 32), (100, 0), (64, 0, 32, 32))  # 1.0
```

Check: mover at (0,0,32,32), velocity (100,0), target (64,0,32,32). Expanded: gx0 = 64-32 = 32, gy0 = 0-32 = -32, gx1 = 32+32+32=96, gy1 = -32+32+32 = 32. Overlap check at t=0: mx=0 < 96 ✓, my=0 < 32 ✓, mx+mw=32 > 32? No (32 > 32 false) → not overlapping. Good.
Slab x: v=100, t1 = (32-0)/100 = 0.32, t2 = (96-0)/100 = 0.96.
Slab y: v=0, lo=-32, hi=32, p=0 → inside → (-inf, inf).
t_enter = 0.32, t_exit = 0.96. Return 0.32. ✓ Normal: ex > ey → nx = -1 (mover moving right, hits left face of target). ✓

Another: miss case: velocity (100, 0) with target (64, 100, 32, 32): gy0 = 68, gy1 = 100+... wait gy0 = 100-32 = 68, gy1 = 68+32+32 = 132. p=my=0 not in [68,132] → (inf,-inf). t_enter = inf > t_exit → None ✓.

Also mention: for y-down coordinates, "landing on top" normal is (0,-1); the math is identical.

Also mention tunneling / substepping and that the returned t is exact, and that the caller should advance mover by velocity*t (optionally with a small skin/bias to avoid floating-point gaps).

Also note: if you want None instead of 0.0 for pre-existing overlap, change that branch.

Brief explanation section: Minkowski expansion + ray cast + slab test.

Format: short explanation with bullets, then
````

</details>

**Output**

````text
(empty)
````

### think run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 3000 · time: 28.88s · 103.9 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (6209 chars)</summary>

````text
We need to write a swept AABB test: moving box `mover` (x, y, w, h) with velocity (vx, vy) over t ∈ [0,1], against static `target` (x, y, w, h). Return time of first contact in [0,1] or None.

Standard approach: Minkowski sum — expand target by mover's extents, then ray-cast the mover's top-left corner (or center) against the expanded box.

Let me define coordinates: x right, y up (or y down — doesn't matter for the algorithm as long as consistent; I'll note it).

Implementation:

```python
def swept_aabb(mover, velocity, target, epsilon=1e-9):
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    # Minkowski expand target by mover's size; ray origin = mover's corner
    ex0, ey0 = tx - mw, ty - mh
    ex1, ey1 = tx + tw, ty + th

    # slab entry/exit times
    if vx > 0:
        t_enter_x = (ex0 - mx) / vx
        t_exit_x  = (ex1 - mx) / vx
    elif vx < 0:
        t_enter_x = (ex1 - mx) / vx
        t_exit_x  = (ex0 - mx) / vx
    else:
        t_enter_x = float('-inf')
        t_exit_x  = float('inf') if ex0 <= mx <= ex1 else float('-inf')
        # careful: if vx == 0 and outside x-range → no overlap ever
    ...
```

Actually for vx == 0: if mx is within [ex0, ex1] (inclusive), x-overlap always holds → enter = -inf, exit = +inf. Else no collision ever → return None.

Then:
t_enter = max(t_enter_x, t_enter_y)
t_exit = min(t_exit_x, t_exit_y)

Collision interval [t_enter, t_exit]. Contact exists if t_exit >= max(t_enter, 0) and t_enter <= 1.

First contact time = max(t_enter, 0.0). But careful about the case where already overlapping at t=0: then t_enter < 0 and t_exit > 0, first contact time = 0 (already touching). That's a valid convention: return 0.0 if already overlapping. Some prefer None. I'll document: returns 0.0 when already overlapping at start.

Also handle zero-thickness / degenerate: if t_enter == t_exit (touching exactly at start) — that's fine.

Edge case: what about grazing contact where the boxes touch along an edge but slab overlap is only a single instant? That gives t_enter == t_exit, which is within tolerance. Fine.

Also need to handle the case where t_enter == t_exit and both are within [0,1] → contact at that instant.

Let me also handle the "already overlapping" case: t_enter <= 0 <= t_exit → return 0.0.

Also should the returned None mean "no contact during [0,1]".

Let me write clean code with axis-agnostic helper maybe. I'll write a readable version.

```python
from math import inf

def swept_aabb(mover, velocity, target):
    """
    Sweep `mover` (x, y, w, h) along `velocity` (vx, vy) for t in [0, 1]
    against a static `target` (x, y, w, h).

    Returns the contact time t in [0, 1] of first overlap, or None if the
    boxes never touch during the sweep. Returns 0.0 if they already overlap
    at t = 0.
    """
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    # --- Minkowski expand target by mover's extents, ray from mover's corner
    lo_x, hi_x = tx - mw, tx + tw
    lo_y, hi_y = ty - mh, ty + th

    # --- X axis slab
    if vx > 0.0:
        t_xin, t_xout = (lo_x - mx) / vx, (hi_x - mx) / vx
    elif vx < 0.0:
        t_xin, t_xout = (hi_x - mx) / vx, (lo_x - mx) / vx
    else:
        if not (lo_x <= mx <= hi_x):
            return None          # parallel to X and outside the slab
        t_xin, t_xout = -inf, inf

    # --- Y axis slab
    if vy > 0.0:
        t_yin, t_yout = (lo_y - my) / vy, (hi_y - my) / vy
    elif vy < 0.0:
        t_yin, t_yout = (hi_y - my) / vy, (lo_y - my) / vy
    else:
        if not (lo_y <= my <= hi_y):
            return None
        t_yin, t_yout = -inf, inf

    t_in  = max(t_xin, t_yin)
    t_out = min(t_xout, t_yout)

    # no overlap, or overlap happens after the move finishes
    if t_in > t_out or t_out < 0.0 or t_in > 1.0:
        return None

    return max(t_in, 0.0)   # 0.0 when already overlapping at start
```

Wait: `t_in > 1.0` — if t_in > 1 then contact after end → None. Correct. But also if t_in is exactly 1.0 → contact at end, return 1.0. Fine.

Also note: with t_in = -inf and t_out = inf (both axes parallel and inside) → returns 0.0 (already overlapping). Good.

Hmm, one subtlety: if vx == 0 and mx exactly on the boundary — inclusive test gives infinite slab, meaning contact possible. That's a grazing edge case; acceptable.

Another subtlety: the "already overlapping" case returns 0.0, which some platformers want to distinguish (e.g., for depenetration). I'll mention that you can check `t_in < 0` to detect it. Maybe offer an optional flag? Keep it simple but mention.

Also mention normal/axis of impact optionally — could add a small note about how to derive which axis was hit (compare t_xin vs t_yin at contact). Maybe add a bonus function `swept_aabb_normal`. The prompt says "Explain briefly then give code." So keep explanation brief, code, maybe a short usage note. I could include a small optional extra but not too much. I'll add a brief note about the normal being derivable, and maybe include a tiny demo/test.

Let me verify with an example: mover at (0,0,1,1) moving right with velocity (5,0), target at (3,0,1,1). Expanded target: lo_x = 3-1 = 2, hi_x = 3+1 = 4. lo_y = -1, hi_y = 2. Ray from (0,0), v=(5,0): t_xin = (2-0)/5 = 0.4, t_xout = (4-0)/5 = 0.8. Y: vy=0, my=0 in [-1,2] → (-inf, inf). t_in = 0.4, t_out = 0.8. Return 0.4. Correct: mover right edge at 1, needs to reach 3 → gap 2, at speed 5 → t=0.4. ✓

Vertical: mover (0,0,1,1), v = (0,-5), target (0,-3,1,1). Expanded: lo_x = -1, hi_x = 1; lo_y = -3-1 = -4, hi_y = -3+1 = -2. Ray from (0,0): vy<0 → t_yin = (hi_y - 0)/vy = (-2)/(-5) = 0.4, t_yout = (-4)/(-5) = 0.8. X: vx=0, mx=0 in [-1,1] → (-inf, inf). t_in = 0.4. ✓ (mover bottom at 0, target top at -2... wait target y=-3, h=1 so target spans y ∈ [-3,-2]. Mover spans [0,1]. Gap = 2. Speed 5 → t = 0.4. ✓)

Miss case: mover (0,0,1,1), v=(5,0), target (3,5,1,1): expanded lo_y = 4, hi_y = 6; my = 0 not in [4,6] → None. ✓

Good. Also mention y-axis convention agnostic.

I'll present: brief explanation (Minkowski expansion + slab/ray casting), code, notes on conventions and edge cases, maybe a quick test snippet.

Keep it reasonably concise.
````

</details>

**Output**

````text
## Idea

Two classic tricks combined:

1. **Minkowski expansion** — grow `target` by `mover`'s width/height. Then the problem reduces to casting a *point* (the mover's origin corner) as a ray against a single box.
2. **Slab test / ray–AABB** — for each axis compute the entry and exit times of the ray with that axis' interval. The overlap interval is `[max(entries), min(exits)]`; clip it to `[0, 1]`.

This gives exact first-contact time, no tunneling, and no dependence on frame rate. The axis convention (y-up or y-down) doesn't matter — the math is symmetric.

Edge cases handled: zero velocity on an axis (infinite slab, or immediate miss if outside it), already-overlapping at `t=0` (returns `0.0`), contact exactly at `t=1`.

```python
from math import inf


def swept_aabb(mover, velocity, target):
    """
    Sweep `mover` = (x, y, w, h) along `velocity` = (vx, vy) over t in [0, 1]
    against a static `target` = (x, y, w, h).

    Returns the time of first contact in [0, 1], or None if the boxes never
    touch during the move. Returns 0.0 if they already overlap at t = 0.
    """
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    # Minkowski-sum the target by the mover's extents; ray origin = mover's corner.
    lo_x, hi_x = tx - mw, tx + tw
    lo_y, hi_y = ty - mh, ty + th

    # --- X slab ---
    if vx > 0.0:
        t_xin, t_xout = (lo_x - mx) / vx, (hi_x - mx) / vx
    elif vx < 0.0:
        t_xin, t_xout = (hi_x - mx) / vx, (lo_x - mx) / vx
    else:
        if not (lo_x <= mx <= hi_x):
            return None            # no motion in x and already outside the slab
        t_xin, t_xout = -inf, inf  # x overlaps for the whole sweep

    # --- Y slab ---
    if vy > 0.0:
        t_yin, t_yout = (lo_y - my) / vy, (hi_y - my) / vy
    elif vy < 0.0:
        t_yin, t_yout = (hi_y - my) / vy, (lo_y - my) / vy
    else:
        if not (lo_y <= my <= hi_y):
            return None
        t_yin, t_yout = -inf, inf

    # --- Combine slabs ---
    t_in  = max(t_xin, t_yin)      # when overlap starts
    t_out = min(t_xout, t_yout)    # when overlap ends

    if t_in > t_out or t_out < 0.0 or t_in > 1.0:
        return None                # disjoint intervals, or contact after t = 1

    return max(t_in, 0.0)          # 0.0 => already overlapping at start
```

## Notes

- **Which side was hit:** compare `t_xin` vs `t_yin` at contact — the larger one is the axis you entered on (sign of the velocity gives the normal). Useful for deciding "landed on floor" vs "bumped head".
- **Depenetration:** if you need to distinguish "already overlapping" from "lands exactly at t=0", check `t_in < 0.0` yourself (or return a tuple instead of a float).
- **Tunneling:** since `t` is exact, a fast mover can never pass through a thin wall — just resolve, then re-sweep the remaining `(1 - t)` for the next obstacle.
- **Floating point:** if you want grazing edge touches
````

### conc3 run=0 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 2000 · time: 38.36s · 52.1 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (217 chars)</summary>

````text
The user is asking for a single-file HTML5 canvas platformer. Output code only. Let's write a solid, complete implementation: tile map, collision detection, coins, patrolling enemies, HUD, acceleration, gravity, jump.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center}
  canvas{background:#87ceeb;image-rendering:pixelated;box-shadow:0 0 30px #000}
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const TILE = 32;
const GRAVITY = 0.5;
const MAX_FALL = 12;

// Legend: # ground, = platform, o coin, E enemy spawn, P player spawn
const MAP = [
"                                                                                ",
"                                                                                ",
"                                                                                ",
"              o   o   o                                                         ",
"             =====                                                           E  ",
"        o                                                                         ",
"       ===            o        o  o                                              ",
"                 ===        ======            ==                                  ",
"    P                    o                E            o   o                     ",
"   ====              ========        =========   ======================          ",
"##########    ####################  ####################      ############        ",
"##########    ####################  ####################      ############        ",
"##########    ####################  ####################      ############        ",
"                                                                                ",
];

const COLS = MAP[0].length;
const ROWS = MAP.length;
const WORLD_W = COLS * TILE;
const WORLD_H = ROWS * TILE;

let tiles = [];
let coins = [];
let enemies = [];
let player;
let camera = { x: 0, y: 0 };
let score = 0;
let coinsLeft = 0;
let keys = {};
let particles = [];

function tileAt(c, r) {
  if (c < 0 || c >= COLS || r < 0 || r >= ROWS) return r >= ROWS ? "#" : " ";
  return tiles[r][c];
}
function solidAt(c, r) {
  const t = tileAt(c, r);
  return t === "#" || t === "=";
}

function buildLevel() {
  tiles = [];
  coins = [];
  enemies = [];
  particles = [];
  score = 0;
  coinsLeft = 0;

  for (let r = 0; r < ROWS; r++) {
    const row = MAP[r].padEnd(COLS, " ").split("");
    for (let c = 0; c < COLS; c++) {
      const ch = row[c];
      if (ch === "o") {
        coins.push({ x: c * TILE + TILE / 2, y: r * TILE + TILE / 2, r: 7, phase: Math.random() * Math.PI * 2, alive: true });
        coinsLeft++;
        row[c] = " ";
      } else if (ch === "E") {
        enemies.push({
          x: c * TILE + 2, y: r * TILE + TILE - 24,
          w: 28, h: 24, vx: 1, vy: 0, dir: 1, alive: true,
          minX: (c - 3) * TILE, maxX: (c + 3) * TILE
        });
        row[c] = " ";
      } else if (ch === "P") {
        player = {
          x: c * TILE + 4, y: r * TILE + TILE - 40,
          w: 24, h: 40, vx: 0, vy: 0,
          speed: 0.5, maxSpeed: 4.2, friction: 0.82,
          jumpPower: -10.5, onGround: false,
          facing: 1, walkAnim: 0
        };
        row[c] = " ";
      }
    }
    tiles.push(row);
  }
}

// ---------- Input ----------
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","Space","KeyW"].includes(e.code)) e.preventDefault();
});
addEventListener("keyup", e => keys[e.code] = false);

// ---------- Physics helpers ----------
function moveBody(b) {
  // Horizontal
  b.x += b.vx;
  resolveX(b);
  // Vertical
  b.y += b.vy;
  resolveY(b);
}

function resolveX(b) {
  const top = Math.floor(b.y / TILE);
  const bot = Math.floor((b.y + b.h - 1) / TILE);
  if (b.vx > 0) {
    const col = Math.floor((b.x + b.w) / TILE);
    for (let r = top; r <= bot; r++)
      if (solidAt(col, r)) { b.x = col * TILE - b.w; b.vx = 0; break; }
  } else if (b.vx < 0) {
    const col = Math.floor(b.x / TILE);
    for (let r = top; r <= bot; r++)
      if (solidAt(col, r)) { b.x = (col + 1) * TILE; b.vx = 0; break; }
  }
}

function resolveY(b) {
  const left = Math.floor((b.x + 2) / TILE);
  const right = Math.floor((b.x + b.w - 2) / TILE);
  b.onGround = false;
  if (b.vy > 0) {
    const row = Math.floor((b.y + b.h) / TILE);
    for (let c = left; c <= right; c++)
      if (solidAt(c, row)) { b.y = row * TILE - b.h; b.vy = 0; b.onGround = true; break; }
  } else if (b.vy < 0) {
    const row = Math.floor(b.y / TILE);
    for (let c = left; c <= right; c++)
      if (solidAt(c, row)) { b.y = (row + 1) * TILE; b.vy = 0; break; }
  }
}

// ---------- Update ----------
function update() {
  const p = player;

  // Acceleration-based movement
  let ax = 0;
  if (keys["ArrowLeft"] || keys["KeyA"]) { ax -= p.speed; p.facing = -1; }
  if (keys["ArrowRight"] || keys["KeyD"]) { ax += p.speed; p.facing = 1; }
  p.vx += ax;
  if (ax === 0) p.vx *= p.friction;
  if (Math.abs(p.vx) < 0.05) p.vx = 0;
  p.vx = Math.max(-p.maxSpeed, Math.min(p.maxSpeed, p.vx));

  // Jump
  if ((keys["ArrowUp"] || keys["Space"] || keys["KeyW"]) && p.onGround) {
    p.vy = p.jumpPower;
    p.onGround = false;
    for (let i = 0; i < 6; i++) spawnParticle(p.x + p.w/2, p.y + p.h, "#ddd", 2);
  }

  p.vy = Math.min(p.vy + GRAVITY, MAX_FALL);
  moveBody(p);
  if (Math.abs(p.vx) > 0.5 && p.onGround) p.walkAnim += Math.abs(p.vx) * 0.05;

  // Fall off world -> respawn
  if (p.y > WORLD_H + 100) {
    score = Math.max(0, score - 5);
    buildLevel();
  }

  // Enemies patrol
  for (const e of enemies) {
    if (!e.alive) continue;
    e.vx = e.dir * 1.2;
    e.vy = Math.min(e.vy + GRAVITY, MAX_FALL);
    moveBody(e);
    // Turn at walls or ledges
    const aheadX = e.dir > 0 ? e.x + e.w + 2 : e.x - 2;
    const aheadCol = Math.floor(aheadX / TILE);
    const footRow = Math.floor((e.y + e.h + 2) / TILE);
    const wall
````

### conc3 run=1 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 2000 · time: 21.26s · 94.1 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (6989 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook for a mid-size company's SOC. They want headings and bullet points, covering: detection signals, triage, containment, eradication, recovery, evidence handling, and communication.

Let me write a comprehensive, practical playbook. I should make it genuinely useful — with severity classification, RACI-ish roles, timelines, specific detection signals (EDR, SIEM, backup anomalies, etc.), specific commands/artifacts, decision points (e.g., decrypt vs. restore), communication templates, and post-incident.

Let me structure it well:

1. Purpose & Scope
2. Roles & Responsibilities (SOC tiers, IR commander, etc.)
3. Severity classification / activation criteria
4. Phase 0: Preparation prerequisites (things that must exist before)
5. Phase 1: Detection & Alerts — detection signals organized by source (EDR, AV, SIEM correlation rules, backup, network, user reports, honeypot/canary, identity)
6. Phase 2: Triage & Validation — questions to answer, initial scoping, encryption confirmation, ransom note, variant identification, blast radius, initial access vector
7. Phase 3: Containment — short-term vs long-term, host, network, identity, backup protection, decision tree
8. Phase 4: Eradication — cleanup, rebuild, credential resets, vulnerability patching, persistence removal
9. Phase 5: Recovery — restore sequencing, priority tiers, validation, decryptor decision, monitoring for re-infection
10. Phase 6: Evidence handling & forensics — chain of custody, what to collect, preservation order, log retention, legal hold
11. Phase 7: Communication — internal/external comms plan, stakeholder map, cadence, templates, escalation
12. Phase 8: Post-incident — lessons learned, metrics, KPIs, roadmap
13. Appendices: runbook checklists, command snippets, ransomware variant notes, ransom payment decision framework, contact tree, tabletop scenarios

I'll include specific technical detail: e.g., detection signals like mass file writes with high entropy, `vssadmin delete shadows`, `wbadmin delete catalog`, `bcdedit /set {default} recoveryenabled No`, `cipher /w`, RMM tool usage (AnyDesk, ScreenConnect), SMB enumeration, `net use`, PsExec, WMI, suspicious scheduled tasks, `HKLM\Software\Microsoft\Windows NT\CurrentVersion\Winlogon`... Also file extension changes, canary files, decoy files.

Include MITRE ATT&CK technique mapping — nice touch.

Also mention Linux/ESXi variants (ESXiArgs), NAS/SAN, cloud workloads, M365/SharePoint, backup immutability, air-gapped backups.

Include timeline expectations (e.g., T+0 to T+24h).

Include decision criteria for paying ransom (data value, downtime cost, decryptor reliability, exfil/leak leverage, insurance).

Let me include tables where useful — severity matrix, comms cadence. Markdown tables are fine here since the user asked for headings and bullets, but tables add value. I'll use a couple.

Length: detailed but not bloated. This should be fairly long — it's a playbook. Aim for something comprehensive, maybe 1800-2500 words equivalent with good structure. Let's be thorough but keep bullets tight.

Let me write it.

I'll use realistic mid-size company assumptions: ~500–2,000 employees, 1–5 SOC analysts, MDR maybe, EDR deployed, no dedicated forensics team (so note when to call DFIR vendor).

Let me draft.

---

# Ransomware Incident Response Playbook

## 1. Overview
- Purpose, scope, assumptions, playbook owner/review cadence, activation triggers.

## 2. Roles
- Incident Commander (IC), Scribe/Timeline Owner, Tech Lead(s), Comms Lead, Legal/Privacy, Vendor liaison, Executive sponsor.
- Note: in mid-size SOC, roles collapse; define who doubles up.

## 3. Severity classification
Table: SEV1 (multi-system/domain encryption or prod down or data exfil confirmed), SEV2 (single site/dept, contained), SEV3 (alert-only, precursor, no encryption).

## 4. Phase 1 — Detection signals
Subsections:
- Endpoint/EDR signals
- Identity/AD signals
- Network signals
- File server / data layer signals
- Backup & infrastructure signals
- Cloud/SaaS signals
- Human signals (users, helpdesk)
- Third-party/external signals (ransom note on pastebin/leak site, threat intel, customer report)
- Detection engineering: recommended SIEM correlation rules with thresholds

## 5. Phase 2 — Triage
- First 30 minutes checklist
- Key questions (10 questions)
- Confirm encryption vs. corruption vs. deletion
- Variant/ID: ransom note, extension, file header check, ID Ransomware, Unpac.me, MalwareBazaar
- Scope assessment
- Decide severity, declare incident, open bridge
- Initial access hypotheses

## 6. Phase 3 — Containment
- Immediate (0–4h)
- Host-level actions
- Network-level
- Identity-level
- Backup protection (critical — immutable, disable backup jobs? Actually protect backup infra)
- Containment patterns: "isolate and preserve" vs "isolate and rebuild"
- Special cases: ESXi, domain controllers, domain-joined vs workgroup, OT/ICS, VPN
- Containment verification

## 7. Phase 4 — Eradication
- Rebuild vs clean
- Persistence sweep checklist
- Credential reset order & scope
- Vulnerability/entry point remediation
- Third-party/app remediation (VPN, edge appliance, RMM, M365 app passwords, service accounts)
- Verification before recovery

## 8. Phase 5 — Recovery
- Restore priority tiers table
- Restore order & dependencies
- Data source selection (backup vs decryptor vs app-level recovery)
- Validation steps
- Phased return to service
- Hypercare monitoring window (e.g., 14–30 days)
- Rollback criteria

## 9. Evidence handling
- Preservation order (volatile-first ordering)
- What to collect per asset type
- Chain of custody log fields
- Storage & naming conventions, hashing
- Legal/insurance considerations, hold
- Log retention & clock sync
- Anti-forensics awareness (what you likely lost)

## 10. Communication
- Stakeholder map & cadence table
- Escalation thresholds
- Template: initial exec notification, all-staff notice, customer notice, leak-site/extortion response, board update
- Do's and don'ts (no ransom amount publicly without approval, single spokesperson, etc.)
- Bridge logistics & status update format

## 11. Ransom/leverage decision framework
- Cost factors, decryptor reliability, exfil, insurance, regulator, precedent, negotiation tactics

## 12. Post-incident
- Lessons learned meeting, timeline reconstruction, report template
- Metrics/KPIs (MTTD, MTTC, MTTR, % immutable coverage, restore test success, backup age)
- Remediation backlog with owners/dates
- Detection engineering feedback loop (new rules)
- Tabletop cadence

## 13. Appendices
- A: Quick-reference command snippets (Windows/Linux/ESXi)
- B: Common artifacts by variant
- C: Checklist one-pagers
- D: Contact tree
- E: Tabletop scenarios

That's a lot. Let me write it tightly. I'll aim for good density.

I should be careful about the "detection signals" being genuinely good and specific. Let me include SIEM rule ideas with pseudo-logic.

Write it now.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** SOC Manager · **Review cadence:** every 6 months or after any SEV1/SEV2 · **Applies to:** all corporate endpoints, servers, virtualization, NAS/file shares, and SaaS tenants

---

## 1. Scope & Assumptions

- **Environment assumed:** ~500–2,000 employees, 1–5 SOC analysts (possibly augmented by MDR), EDR on endpoints/servers, centralized SIEM, immutable/offline backups, hybrid AD + M365, no in-house forensic team (DFIR vendor on retainer).
- **In scope:** encryption/destruction events, precursor activity (recon, exfil, initial access), and extortion/leak events without encryption.
- **Out of scope:** pure availability incidents (outage without attacker activity) — handled by IT ops, but the bridge is opened if cause is unclear.
- **Playbook activation triggers:** EDR ransomware-behavior detection, ≥N file-extension changes in a window, helpdesk flood, backup job failure across multiple servers, or external report (leak site, customer, threat intel).

---

## 2. Roles & Responsibilities

> In a mid-size SOC, roles collapse. Define the *doubles* explicitly before an incident.

| Role | Primary
````

### conc3 run=2 (baseline: LM Studio MLX (oMLX) + MTP depth 2)

tokens: 2000 · time: 55.67s · 35.9 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (268 chars)</summary>

````text
The user wants a complete single-file HTML5 canvas platformer. Output code only. Write a solid implementation: tilemap, physics with acceleration/friction, jump, coyote time if needed, coins, patrolling enemies, collision detection, stomp to defeat enemies, score HUD.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Canvas Platformer</title>
<style>
  html, body { margin: 0; height: 100%; background: #1a1a2e; display: flex; align-items: center; justify-content: center; }
  canvas { background: #87ceeb; box-shadow: 0 8px 30px rgba(0,0,0,.5); image-rendering: pixelated; }
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const TILE = 32;
const GRAVITY = 0.55;
const MAX_FALL = 14;

// ---------------------------------------------------------------------------
// Level: '#' ground, 'B' brick, 'C' coin, 'E' enemy spawn, 'P' player spawn
// ---------------------------------------------------------------------------
const LEVEL = [
"                                                                                ",
"                                                                                ",
"              C            C C C                                                ",
"             BBB          BBBBBBB              C                                ",
"                                        C     BBB          C C C                ",
"   C C                          C      BBB            C    BBBBB        C C     ",
"  BBBBB        C    C          BBB                    BBB              BBBBB    ",
"            E BBBBB  E                E      E                    E             ",
"   P                   C   C          BBB    BB    C   C   C   C                ",
"BBBBBBBBB   BBBBBBBBBBBBBBBBBBB  BBBBBBBBBBBBBBBB BBBBBBBBBBBBBBBB  BBBBBBBBBBBB",
"BBBBBBBBB   BBBBBBBBBBBBBBBBBBB  BBBBBBBBBBBBBBBB BBBBBBBBBBBBBBBB  BBBBBBBBBBBB",
"                                                                                ",
];

const COLS = LEVEL[0].length;
const ROWS = LEVEL.length;
const WORLD_W = COLS * TILE;
const WORLD_H = ROWS * TILE;

let tiles, coins, enemies, player, camera, score, gameState, particles;

function solidAt(cx, cy) {
  if (cx < 0 || cx >= COLS || cy < 0 || cy >= ROWS) return cy >= ROWS; // floor at edges? no: side walls solid
  if (cx < 0 || cx >= COLS) return true;
  return tiles[cy][cx] === "#";
}

function resetGame() {
  tiles = [];
  coins = [];
  enemies = [];
  particles = [];
  score = 0;
  gameState = "play";

  for (let y = 0; y < ROWS; y++) {
    tiles[y] = [];
    for (let x = 0; x < COLS; x++) {
      const ch = LEVEL[y][x];
      tiles[y][x] = (ch === "#" || ch === "B") ? "#" : ".";
      if (ch === "C") coins.push({ x: x * TILE + TILE/2, y: y * TILE + TILE/2, r: 8, phase: Math.random() * Math.PI * 2, taken: false });
      if (ch === "E") enemies.push(makeEnemy(x * TILE, y * TILE));
      if (ch === "P") player = makePlayer(x * TILE, y * TILE);
    }
  }
  camera = { x: 0, y: 0 };
}

function makePlayer(x, y) {
  return {
    x, y, w: 22, h: 30,
    vx: 0, vy: 0,
    accel: 0.5, decel: 0.7, maxSpeed: 4.2,
    jumpPower: 11.5,
    onGround: false,
    coyote: 0,
    jumpBuffer: 0,
    facing: 1,
    invuln: 0,
    animT: 0
  };
}

function makeEnemy(x, y) {
  return {
    x, y: y + (TILE - 26), w: 26, h: 26,
    vx: 1.1, vy: 0,
    dir: 1,
    alive: true,
    squashT: 0,
    animT: Math.random() * 10
  };
}

// ---------------------------------------------------------------------------
// Input
// ---------------------------------------------------------------------------
const keys = {};
window.addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","ArrowLeft","ArrowRight","Space"].includes(e.code)) e.preventDefault();
  if (e.code === "KeyR" && gameState !== "play") resetGame();
});
window.addEventListener("keyup", e => keys[e.code] = false);

// ---------------------------------------------------------------------------
// Physics helpers (AABB vs tilemap, axis-separated)
// ---------------------------------------------------------------------------
function moveAndCollide(ent) {
  // Horizontal
  ent.x += ent.vx;
  let top = Math.floor(ent.y / TILE);
  let bot = Math.floor((ent.y + ent.h - 0.01) / TILE);
  if (ent.vx > 0) {
    const cx = Math.floor((ent.x + ent.w) / TILE);
    for (let cy = top; cy <= bot; cy++)
      if (solidAt(cx, cy)) { ent.x = cx * TILE - ent.w; ent.vx = 0; break; }
  } else if (ent.vx < 0) {
    const cx = Math.floor(ent.x / TILE);
    for (let cy = top; cy <= bot; cy++)
      if (solidAt(cx, cy)) { ent.x = (cx + 1) * TILE; ent.vx = 0; break; }
  }

  // Vertical
  ent.y += ent.vy;
  let left = Math.floor(ent.x / TILE);
  let right = Math.floor((ent.x + ent.w - 0.01) / TILE);
  ent.onGround = false;
  if (ent.vy > 0) {
    const cy = Math.floor((ent.y + ent.h) / TILE);
    for (let cx = left; cx <= right; cx++)
      if (solidAt(cx, cy)) { ent.y = cy * TILE - ent.h; ent.vy = 0; ent.onGround = true; break; }
  } else if (ent.vy < 0) {
    const cy = Math.floor(ent.y / TILE);
    for (let cx = left; cx <= right; cx++)
      if (solidAt(cx, cy)) { ent.y = (cy + 1) * TILE; ent.vy = 0; break; }
  }
}

function overlaps(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

// ---------------------------------------------------------------------------
// Update
// ---------------------------------------------------------------------------
function update() {
  if (gameState !== "play") return;

  const p = player;

  // --- Player horizontal movement with acceleration ---
  const left  = keys["ArrowLeft"] || keys["KeyA"];
  const right = keys["ArrowRight"] || keys["KeyD"];
  const jump  = keys["ArrowUp"] || keys["Space"] || keys["KeyW"];

  if (left && !right) {
    p.vx -= p.accel;
    p.facing = -1;
  } else if (right && !left) {
    p.vx += p.accel;
    p.facing = 1;
  } else {
    // friction
    if (p.vx > 0) { p.vx = Math.max(0, p.vx - p.decel); }
    else if (p.vx < 0) { p.vx = Math.min(0, p.vx + p.decel); }
  }
  p.vx = Math.max(-p.maxSpeed, Math.min(p.maxSpeed, p.vx));
  if (Math.abs(p.vx) > 0.5) p.animT += Math.abs(p.vx) * 0.06;

  // --- Jumping: coyote time + jump buffer + variable jump height ---
  p.coyote = p.onGround ? 6 : Math.max(0, p.coyote - 1);
  p.jumpBuffer = jump ? Math.max
````

### code run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 3000 · time: 14.0s · 214.3 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (161 chars)</summary>

````text
Write a single-file HTML canvas platformer: tilemap, acceleration, gravity, jump, coins, patrolling enemies, HUD, score. Keep it reasonably compact and complete.
````

</details>

**Output**

````text
```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Canvas Platformer</title>
<style>
  html, body { margin: 0; height: 100%; background: #1a1a2e; display: flex; align-items: center; justify-content: center; }
  canvas { background: #87ceeb; box-shadow: 0 0 30px rgba(0,0,0,.6); }
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const TILE = 32;
const GRAVITY = 0.55;
const MAX_SPEED = 4.2;
const ACCEL = 0.5;
const FRICTION = 0.82;
const JUMP_VEL = -11.5;

// # ground, X platform, C coin, E enemy spawn, P player spawn
const MAP = [
  "                                        ",
  "                                        ",
  "                 C                      ",
  "              XXXXXXX          C C      ",
  "        C                          XXX   ",
  "       XXX      C        C C           C",
  "                 XXXXXXXXXX      E      ",
  "    C                          XXXXXXX  ",
  "   XXX     C C                          ",
  "           XXXX     C        C     C    ",
  "  P              E  XXXXXXX  XXX   XXX  ",
  "####################  #########   ######",
  "####################  #########   ######",
];

const COLS = MAP[0].length, ROWS = MAP.length;
const WORLD_W = COLS * TILE, WORLD_H = ROWS * TILE;

let tiles, coins, enemies, player, score, camX, camY, keys = {}, gameOver = false, won = false;

function tileAt(cx, cy) {
  if (cx < 0 || cx >= COLS) return "#";
  if (cy < 0 || cy >= ROWS) return " ";
  return tiles[cy][cx];
}
function solidAt(px, py) {
  const t = tileAt(Math.floor(px / TILE), Math.floor(py / TILE));
  return t === "#" || t === "X";
}

function reset() {
  tiles = MAP.map(r => r.split(""));
  coins = []; enemies = [];
  for (let y = 0; y < ROWS; y++) for (let x = 0; x < COLS; x++) {
    const c = tiles[y][x];
    if (c === "C") { coins.push({ x: x*TILE+TILE/2, y: y*TILE+TILE/2, r: 8, taken: false, t: Math.random()*6 }); tiles[y][x] = " "; }
    if (c === "E") { enemies.push({ x: x*TILE, y: y*TILE, w: 26, h: 26, vx: 1.2, dir: 1, alive: true }); tiles[y][x] = " "; }
    if (c === "P") { player = { x: x*TILE+3, y: y*TILE, w: 22, h: 30, vx: 0, vy: 0, onGround: false, face: 1 }; tiles[y][x] = " "; }
  }
  score = 0; camX = 0; camY = 0; gameOver = false; won = false;
}

// Input
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","Space"].includes(e.code)) e.preventDefault();
  if ((gameOver || won) && e.code === "KeyR") reset();
});
addEventListener("keyup", e => keys[e.code] = false);

function moveEntity(e) {
  // Horizontal
  e.x += e.vx;
  if (e.vx > 0) {
    if (solidAt(e.x + e.w, e.y) || solidAt(e.x + e.w, e.y + e.h - 1)) {
      e.x = Math.floor((e.x + e.w) / TILE) * TILE - e.w - 0.01; e.vx = 0; e.hitWall = 1;
    } else if (e.vx < 0) e.hitWall = 0;
  } else if (e.vx < 0) {
    if (solidAt(e.x, e.y) || solidAt(e.x, e.y + e.h - 1)) {
      e.x = (Math.floor(e.x / TILE) + 1) * TILE + 0.01; e.vx = 0; e.hitWall = -1;
    }
  }
  // Vertical
  e.vy += GRAVITY;
  if (e.vy > 14) e.vy = 14;
  e.y += e.vy;
  e.onGround = false;
  if (e.vy > 0) {
    if (solidAt(e.x + 2, e.y + e.h) || solidAt(e.x + e.w - 2, e.y + e.h)) {
      e.y = Math.floor((e.y + e.h) / TILE) * TILE - e.h;
      e.vy = 0; e.onGround = true;
    }
  } else if (e.vy < 0) {
    if (solidAt(e.x + 2, e.y) || solidAt(e.x + e.w - 2, e.y)) {
      e.y = (Math.floor(e.y / TILE) + 1) * TILE; e.vy = 0;
    }
  }
}

function update() {
  if (gameOver || won) return;
  const p = player;

  // Player control
  if (keys.ArrowLeft || keys.KeyA) { p.vx -= ACCEL; p.face = -1; }
  if (keys.ArrowRight || keys.KeyD) { p.vx += ACCEL; p.face = 1; }
  if (!(keys.ArrowLeft || keys.KeyA || keys.ArrowRight || keys.KeyD)) p.vx *= FRICTION;
  if (Math.abs(p.vx) < 0.05) p.vx = 0;
  p.vx = Math.max(-MAX_SPEED, Math.min(MAX_SPEED, p.vx));

  if ((keys.ArrowUp || keys.Space || keys.KeyW) && p.onGround) {
    p.vy = JUMP_VEL; p.onGround = false;
  }
  // Variable jump height
  if (!(keys.ArrowUp || keys.Space || keys.KeyW) && p.vy < -4) p.vy = -4;

  moveEntity(p);

  // Fell off world
  if (p.y > WORLD_H + 100) { gameOver = true; }

  // Coins
  for (const c of coins) {
    if (c.taken) continue;
    c.t += 0.15;
    const dx = (p.x + p.w/2) - c.x, dy = (p.y + p.h/2) - c.y;
    if (dx*dx + dy*dy < (c.r + 14) * (c.r + 14)) { c.taken = true; score += 10; }
  }

  // Enemies
  for (const e of enemies) {
    if (!e.alive) continue;
    e.vx = e.dir * 1.2;
    moveEntity(e);
    if (e.hitWall) e.dir *= -1;
    // Ledge check
    const aheadX = e.dir > 0 ? e.x + e.w + 2 : e.x - 2;
    if (e.onGround && !solidAt(aheadX, e.y + e.h + 4)) e.dir *= -1;

    // Player collision
    if (p.x < e.x + e.w && p.x + p.w > e.x && p.y < e.y + e.h && p.y + p.h > e.y) {
      if (p.vy > 0 && p.y + p.h - p.vy <= e.y + 8) {
        e.alive = false; score += 25; p.vy = JUMP_VEL * 0.6; // stomp
      } else {
        gameOver = true;
      }
    }
  }

  if (coins.length && coins.every(c => c.taken)) won = true;

  // Camera
  const tx = p.x + p.w/2 - canvas.width/2;
  const ty = p.y + p.h/2 - canvas.height/2;
  camX += (tx - camX) * 0.1;
  camY += (ty - camY) * 0.1;
  camX = Math.max(0, Math.min(WORLD_W - canvas.width, camX));
  camY = Math.max(0, Math.min(WORLD_H - canvas.height, camY));
}

function draw() {
  ctx.fillStyle = "#87ceeb";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Parallax clouds
  ctx.fillStyle = "rgba(255,255,255,.7)";
  for (let i = 0; i < 6; i++) {
    const cx = ((i * 331 + 100) - camX * 0.3) % (WORLD_W + 200) - 100;
    const cy = 40 + (i % 3) * 55 - camY * 0.2;
    ctx.beginPath();
    ctx.ellipse(cx, cy, 46, 16, 0, 0, Math.PI*2);
    ctx.ellipse(cx + 30, cy + 6, 30, 12, 0, 0, Math.PI*2);
    ctx.fill();
  }

  ctx.save();
  ctx.translate(-Math.round(camX), -Math.round(camY));

  // Tiles
  const x0 = Math.floor(camX / TILE), x1 = Math.ceil((camX + canvas.width) / TILE);
  const y0 = Math.floor(camY / TILE), y1 = Math.ceil((camY + canvas.height) / TILE);
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
    const t = tileAt(x, y);
    if (t === "#") {
      ctx.fillStyle = "#6b4226";
      ctx.fillRect(x*TILE, y*TILE, TILE, TILE);
      if (tileAt(x, y-1) !== "#") { ctx.fillStyle = "#3e9b3e"; ctx.fillRect(x*TILE, y*TILE, TILE, 8); }
    } else if (t === "X") {
      ctx.fillStyle = "#9c6b3f";
      ctx.fillRect(x*TILE, y*TILE, TILE, TILE);
      ctx.fillStyle = "#c48a52";
      ctx.fillRect(x*TILE, y*TILE, TILE, 6);
    }
  }

  // Coins
  for (const c of coins) {
    if (c.taken) continue;
    const wob = Math.sin(c.t) * 3;
    const squish = Math.abs(Math.cos(c.t));
    ctx.save();
    ctx.translate(c.x, c.y + wob);
    ctx.scale(squish * 0.8 + 0.2, 1);
    ctx.fillStyle = "#ffd700";
    ctx.beginPath(); ctx.arc(0, 0, c.r, 0, Math.PI*2); ctx.fill();
    ctx.fillStyle = "#b8860b";
    ctx.beginPath(); ctx.arc(0, 0, c.r * 0.5, 0, Math.PI*2); ctx.fill();
    ctx.restore();
  }

  // Enemies
  for (const e of enemies) {
    if (!e.alive) continue;
    ctx.fillStyle = "#8e44ad";
    ctx.beginPath();
    ctx.roundRect(e.x, e.y + 6, e.w, e.h - 6, 6);
    ctx.fill();
    // Eyes
    ctx.fillStyle = "#fff";
    const ex = e.dir > 0 ? e.x + e.w - 12 : e.x + 4;
    ctx.fillRect(ex, e.y + 10, 8, 8);
    ctx.fillStyle = "#000";
    ctx.fillRect(ex + (e.dir > 0 ? 4 : 0), e.y +
````

### code run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 2995 · time: 14.75s · 203.1 tok/s · finish: stop · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (199 chars)</summary>

````text
Write a complete single-file HTML canvas platformer. Keep it reasonably compact but complete: tile map, AABB collision, acceleration/friction, jump, coins, patrolling enemies, stomp kills, score HUD.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center}
  canvas{background:#87ceeb;box-shadow:0 0 20px #000}
</style>
</head>
<body>
<canvas id="game" width="800" height="480"></canvas>
<script>
"use strict";
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// ---- Tile map: # ground, = platform, C coin, E enemy, P player start ----
const MAP = [
"................................................................",
"................................................................",
"................................................................",
"....................C...........................................",
"..................===...........C..C..C.........................",
"..............C..................................................",
"............===..........E..........====...........C..C........",
"..........................===.....................======........",
".......C..C........E...................C...................C...C",
".....======........===.......C..C.....===........E....========...",
"..................................................===............",
"..P....................................E...........................",
"####################..######################..###################",
"####################..######################..###################"
];
const COLS = MAP[0].length, ROWS = MAP.length;
const W = COLS * TILE, H = ROWS * TILE;

let tiles, coins, enemies, player, score, camX;

function tileAt(cx, cy){
  if (cx < 0 || cx >= COLS) return "#";
  if (cy < 0 || cy >= ROWS) return ".";
  return tiles[cy][cx];
}
function solidAt(px, py){
  return tileAt(Math.floor(px / TILE), Math.floor(py / TILE)) === "#";
}

function reset(){
  tiles = []; coins = []; enemies = []; score = 0; camX = 0;
  for (let y = 0; y < ROWS; y++){
    tiles[y] = [];
    for (let x = 0; x < COLS; x++){
      const ch = MAP[y][x];
      tiles[y][x] = (ch === "#" || ch === "=") ? ch : ".";
      if (ch === "C") coins.push({x: x*TILE+8, y: y*TILE+8, w:16, h:16, taken:false, bob:Math.random()*6.28});
      if (ch === "E") enemies.push({x: x*TILE, y: y*TILE, w:28, h:28, vx:1, dir:1, alive:true});
      if (ch === "P") player = {x: x*TILE, y: y*TILE, w:24, h:30, vx:0, vy:0, onGround:false, face:1};
    }
  }
}

// ---- Input ----
const keys = {};
addEventListener("keydown", e => { keys[e.code] = true; if (e.code === "Space" || e.code.startsWith("Arrow")) e.preventDefault(); });
addEventListener("keyup",   e => { keys[e.code] = false; });

// ---- Physics helpers ----
function moveX(e){
  e.x += e.vx;
  const top = e.y + 1, bot = e.y + e.h - 1;
  if (e.vx > 0){
    if (solidAt(e.x + e.w, top) || solidAt(e.x + e.w, bot)) { e.x = Math.floor((e.x + e.w)/TILE)*TILE - e.w - 0.01; e.vx = 0; e.hitWall = true; }
  } else if (e.vx < 0){
    if (solidAt(e.x, top) || solidAt(e.x, bot)) { e.x = (Math.floor(e.x/TILE)+1)*TILE + 0.01; e.vx = 0; e.hitWall = true; }
  }
}
function moveY(e){
  e.y += e.vy;
  e.onGround = false;
  const left = e.x + 2, right = e.x + e.w - 2;
  if (e.vy > 0){
    if (solidAt(left, e.y + e.h) || solidAt(right, e.y + e.h)){
      e.y = Math.floor((e.y + e.h)/TILE)*TILE - e.h;
      e.vy = 0; e.onGround = true;
    }
  } else if (e.vy < 0){
    if (solidAt(left, e.y) || solidAt(right, e.y)){
      e.y = (Math.floor(e.y/TILE)+1)*TILE;
      e.vy = 0;
    }
  }
}
function overlap(a, b){
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

// ---- Update ----
const ACC = 0.5, MAXSPD = 4.2, FRICTION = 0.82, GRAV = 0.5, JUMP = -10.5;

function update(){
  // player control
  let moving = false;
  if (keys.ArrowLeft || keys.KeyA){ player.vx -= ACC; player.face = -1; moving = true; }
  if (keys.ArrowRight || keys.KeyD){ player.vx += ACC; player.face = 1; moving = true; }
  if (!moving) player.vx *= FRICTION;
  player.vx = Math.max(-MAXSPD, Math.min(MAXSPD, player.vx));
  if (Math.abs(player.vx) < 0.05) player.vx = 0;

  if ((keys.Space || keys.ArrowUp || keys.KeyW) && player.onGround){
    player.vy = JUMP;
    player.onGround = false;
  }
  if (!(keys.Space || keys.ArrowUp || keys.KeyW) && player.vy < -4) player.vy = -4; // variable jump

  player.vy += GRAV;
  if (player.vy > 12) player.vy = 12;
  moveX(player);
  moveY(player);

  // fell off world
  if (player.y > H + 100){ reset(); return; }

  // coins
  for (const c of coins){
    if (!c.taken && overlap(player, c)){ c.taken = true; score += 10; }
  }

  // enemies
  for (const en of enemies){
    if (!en.alive) continue;
    en.hitWall = false;
    en.vy = (en.vy || 0) + GRAV;
    if (en.vy > 12) en.vy = 12;
    en.vx = en.dir * 1.2;
    moveX(en);
    if (en.hitWall) en.dir *= -1;
    moveY(en);
    // ledge check
    if (en.onGround){
      const aheadX = en.dir > 0 ? en.x + en.w + 2 : en.x - 2;
      const footY = en.y + en.h + 2;
      if (!solidAt(aheadX, footY)) en.dir *= -1;
    }
    // player collision
    if (overlap(player, en)){
      if (player.vy > 0 && player.y + player.h - en.y < 14){
        en.alive = false; score += 25; player.vy = -7; // bounce
      } else {
        score = Math.max(0, score - 10);
        player.vx = (player.x < en.x ? -1 : 1) * 5;
        player.vy = -5;
      }
    }
  }

  // camera
  const target = player.x + player.w/2 - canvas.width/2;
  camX += (target - camX) * 0.1;
  camX = Math.max(0, Math.min(W - canvas.width, camX));
}

// ---- Draw ----
function draw(){
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.save();
  ctx.translate(-Math.round(camX), 0);

  // parallax hills
  ctx.fillStyle = "#6bb3d6";
  for (let i = 0; i < 12; i++){
    const bx = i * 260 - camX * 0.3;
    ctx.beginPath();
    ctx.arc(bx, H - 40, 120, Math.PI, 0);
    ctx.fill();
  }

  // tiles
  for (let y = 0; y < ROWS; y++){
    for (let x = 0; x < COLS; x++){
      const t = tiles[y][x];
      if (t === ".") continue;
      const px = x * TILE, py = y * TILE;
      if (t === "#"){
        ctx.fillStyle = "#7a4a21";
        ctx.fillRect(px, py, TILE, TILE);
        ctx.fillStyle = "#3f9b3f";
        if (tileAt(x, y-1) !== "#") ctx.fillRect(px, py, TILE, 8);
      } else { // "="
        ctx.fillStyle = "#b5824a";
        ctx.fillRect(px, py, TILE, TILE);
        ctx.fillStyle = "#8a5f33";
        ctx.fillRect(px, py + TILE - 6, TILE, 6);
      }
    }
  }

  // coins
  const t = performance.now() / 1000;
  for (const c of coins){
    if (c.taken) continue;
    const bob = Math.sin(t * 3 + c.bob) * 3;
    ctx.fillStyle = "#ffd700";
    ctx.beginPath();
    ctx.arc(c.x + 8, c.y + 8 + bob, 8, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = "#b8860b";
    ctx.beginPath();
    ctx.arc(c.x + 8, c.y + 8 + bob, 4, 0, Math.PI * 2);
    ctx.fill();
  }

  // enemies
  for (const en of enemies){
    if (!en.alive) continue;
    ctx.fillStyle = "#8b2fc9";
    ctx.fillRect(en.x, en.y, en.w, en.h);
    ctx.fillStyle = "#fff";
    const ex = en.dir > 0 ? en.x + 16 : en.x + 4;
    ctx.fillRect(ex, en.y + 6, 8, 8);
    ctx.fillStyle = "#000";
    ctx.fillRect(ex + (en.dir > 0 ? 3 : 1), en.y + 9, 4, 4);
  }

  // player
  ctx.fillStyle = "#e74c3c";
  ctx.fillRect(player.x, player.y, player.w, player.h);
  ctx.fillStyle = "#fff";
  ctx.fillRect(player.x + (player.face > 0 ? 14 : 4), player.y + 6, 7, 7);
  ctx.fillStyle = "#000";
  ctx.fillRect(player.x + (player.face > 0 ? 16 : 4), player.y + 8, 3, 3);

  ctx.restore();

  // HUD
  ctx.fillStyle = "rgba(0,0,0,0.5)";
  ctx.fillRect(0, 0, canvas.width, 34);
  ctx.fillStyle = "#fff";
  ctx.font = "bold 18px monospace";
  ctx.fillText("SCORE: " + score, 12, 23);
  const remaining = coins.filter(c => !c.taken).length;
  ctx.fillText("COINS LEFT: " + remaining, canvas.width - 170, 23);

  if (remaining === 0){
    ctx.fillStyle = "#ffd700";
    ctx.font = "bold 32px monospace";
    ctx.textAlign = "center";
    ctx.fillText("ALL COINS COLLECTED!", canvas.width/2, canvas.height/2);
    ctx.textAlign = "left";
  }
}

// ---- Main loop ----
reset();
function loop(){
  update();
  draw();
  requestAnimationFrame(loop);
}
loop();
</script>
</body>
</html>
````

### prose run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 3000 · time: 29.82s · 100.6 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (936 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook for a mid-size company's SOC. Use headings and bullets. Let me write a comprehensive, practical playbook. Include phases: detection signals, triage/severity, containment, eradication, recovery, evidence handling, communications, plus roles, tooling, timelines, playbooks for variants, lessons learned, appendices (contact lists, commands, decision trees).

Let me make it detailed and usable. Include severity classification (P1-P4), RACI, golden hour actions, specific technical checks (Windows Event IDs, Sysmon, EDR queries), backup validation, encryption ratio, shadow copies, domain admin compromise, double extortion, decryption tools (No More Ransom, Carnak, BlackCat/ALPHV, Akira, Cl0p, LockBit), ransom negotiation, legal/privacy (breach notification), insurance, forensics.

Format: markdown headings, bullets, tables where useful. Reasonably long but organized.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** Security Operations Center (SOC)
**Applies to:** All production systems, endpoints, servers, cloud workloads, and NAS/file shares
**Review cycle:** Quarterly, or after every P1/P2 incident
**Related documents:** IR Plan, Backup & Retention Policy, BCP/DR Plan, Comms Plan, Vendor Contact Sheet

---

## 1. Scope, Assumptions, and Ground Rules

- **Company profile assumed:** ~300–2,000 employees, 24/7 SOC (or MDR provider), centralized EDR, centralized logging/SIEM, on-prem + cloud hybrid, tiered backup infrastructure, no dedicated in-house forensics team (use retainer vendor).
- **Definition of ransomware incident:** Any confirmed or strongly suspected event where files, databases, or shares are encrypted, renamed, deleted, or made inaccessible by malicious or malicious-looking activity, **with or without a ransom note**.
- **Ground rules:**
  - Assume **double extortion** (encryption + data theft) until proven otherwise.
  - Assume **identity/credential compromise** is possible until domain admin accounts are proven clean.
  - Assume the **backup infrastructure is a target** — verify before trusting it.
  - Do **not** reboot, restore, wipe, or reimage anything until evidence capture is complete (see §7).
  - Declare the incident formally; a single named **Incident Commander (IC)** owns decisions.

---

## 2. Roles and Responsibilities

| Role | Who | Primary Responsibilities |
|---|---|---|
| **Incident Commander (IC)** | SOC Manager / IR Lead | Declares incident, owns timeline, makes pay/don't-pay and restore-order decisions, single point of escalation |
| **SOC Lead / Triage** | On-call SOC analyst | Detection validation, alert enrichment, scope identification, telemetry preservation |
| **IR Lead (Technical)** | Senior IR/DFIR engineer | Forensics, root cause, eradication plan, decryption/restore validation |
| **IT Infrastructure Lead** | Systems/VMware/Storage admin | Host isolation, restore execution, AD rebuild, network changes |
| **Application / Business Owner** | App owners per critical service | Business impact validation, UAT of restored systems, restore prioritization |
| **Identity Lead** | AD/Entra admin | Credential resets, Kerberos/krbtgt, tiered admin model, trust and federation checks |
| **Network Lead** | Network engineer | Segmentation, egress blocking, DNS/proxy controls, WAN/bandwidth for restores |
| **Data Protection Lead** | Backup admin | Backup integrity verification, restore orchestration, offsite/cloud tier retrieval |
| **Legal / Privacy Counsel** | In-house or outside counsel | Regulatory notification, privilege over forensics, contract/liability review |
| **Communications Lead** | Corporate Comms / PR | Internal, customer, and external messaging; status page updates |
| **Executive Sponsor** | CIO or CFO delegate | Budget approval, ransom/payment authority, escalation to board |
| **Cyber Insurance Broker/Carrier** | Broker | Notice of claim, panel vendor requirements, consent for spend |
| **Vendor / MDR / Forensics** | Retained partner | Deep forensics, decryption tooling, memory analysis |

**Staffing note for mid-size orgs:** the same person may hold 2–3 roles, but **IC and Technical Lead must be separate** so the IC can run communications and decisions without getting pulled into keystrokes.

---

## 3. Phase 0 — Detection Signals

### 3.1 High-Fidelity Signals (treat as probable ransomware)

- Ransom note / readme files: `*.txt`, `*.html`, `*_RESTORED.*`, `readme.txt`, `decrypt_*.txt`, `!restore_*`, `HOW_TO_RESTORE`, per-directory notes.
- New or unusual file extensions appended by the encryptor: `.lockbit`, `.akira`, `.cl0p`, `.blackcat`, `.royans`, `.safepay`, `.abcd`, `.qakzak`, `.81`, etc.
- Sudden spike in **file write/rename entropy** — thousands of writes per second per host on file servers or NAS.
- EDR detection: "mass file modification," "encryption behavior," "ransomware — generic," "file extension change burst," "shadow copy deletion," "backup catalog deletion."
- Users reporting "everything is `####`" or apps failing to open documents; helpdesk ticket surge.
- **Share/NTFS-level symptoms:** files present but zero-byte, or original files renamed with random 16-char names.
- Backup jobs failing or completing with abnormally low changed-block counts (nothing to back up because files were rewritten in place).
- Antivirus/EDR service stopped, Windows Defender real-time protection disabled, `MsMpEng.exe` gone.

### 3.2 Pre-Encryption / Precursor Signals (early warning)

- **Initial access indicators:**
  - VPN or RDP logins from new geographies, new ASNs, impossible travel, or leaked-credential hits.
  - Valid credentials used against **VDI/terminal servers** at unusual hours.
  - Exchange/OWA brute-force or password-spray success; MFA fatigue prompts accepted.
  - Phishing click → `winword.exe` → `cmd.exe`/`powershell.exe` → `mshta.exe` child process chains.
- **Discovery / lateral movement:**
  - `PsExec`, `WMI`, `WinRM`, `sc.exe create`, `schtasks /create`, `atexec` patterns.
  - SMB admin share (`C$`, `ADMIN$`, `IPC$`) writes to many hosts in short order.
  - BloodHound-style recon: `nltest`, `dsquery`, `Get-ADComputer`, LDAP enumeration volume.
  - Service account logons to workstations (tiering violation).
- **Defense evasion:**
  - `vssadmin delete shadows`, `wmic shadowcopy delete`, `wbadmin delete catalog`.
  - `net stop` / `sc stop` on backup, AV, or SQL services.
  - `cipher /w`, `sdelete`, `esentutl /y` (secure delete of originals).
  - EDR/agent uninstalled, tamper protection off, `bcdedit` reboot into safe mode.
  - `certutil`, `bitsadmin`, `rundll32`, `regsvr32`, `msiexec` from unusual parents.
- **Exfiltration / staging:**
  - Large outbound transfers to a single external IP over 443/8443 sustained for hours.
  - Staging directories: `C:\PerfLogs`, `C:\ProgramData\`, `\temp`, `C:\Windows\Temp` with tens/hundreds of GB.
  - Rclone, WinSCP, Mega/sync clients, `7-Zip`/`WinRAR` archives of shares.
  - Cloud storage sync clients (Dropbox/Box/OneDrive/S3 CLI) with unusual volumes.
- **Identity signals:**
  - New domain admin, new service principal, new SMTP relay, added forward/`HiddenFromAddressLists` on mailboxes.
  - GPO changes, new scheduled task at startup, new local admin on many hosts.
  - Kerberos golden/silver ticket indicators; krbtgt password never rotated.
- **Network signals:**
  - DNS beaconing / long TXT lookups, DGA-looking hostnames, newly registered domains.
  - SMB traffic between VLANs that should be silent (e.g., user LAN → server farm).
  - Firewall hits on 445/139/3389/5985 between segments.

### 3.3 Detection Coverage Gaps to Close

- Ensure **file-share telemetry** exists (NAS may be blind spot) — enable change auditing or ingest NAS audit logs.
- Alert on **backup infrastructure changes** (separate credentials, immutable/offline copies, retention changes).
- Alert on **EDR agent going offline** > 24h (blind host = likely first victim or first casualty).
- Tune for **after-hours** and **weekend** activity; many ransomware detonations occur Fri night–Sun.
- Feed **threat intel on the ransomware family** (new variants appear faster than signatures).

---

## 4. Phase 1 — Triage and Classification (Target: 0–60 minutes)

### 4.1 First 15 Minutes (SOC Analyst)

- Acknowledge alert; confirm it is **not** a false positive (legit bulk job? archive tool? antivirus scan? DB index rebuild?).
- Capture screenshots/photo of an affected screen or file share (**ransom note visible**) before anything is cleaned.
- Identify the **patient zero / first affected asset** if possible: sort file-modification timestamps ascending.
- Identify **blast radius**: which hosts, shares, sites, business units, and environments (prod/dev/DR).
- Determine whether the event is **active** (still encrypting) or **staged/complete**.
- Open an incident record in the ticketing system; start a **shared incident timeline document** (UTC + local time, both).
- Notify on-call IR Lead; IC decides whether to declare P1.

### 4.2 Severity Classification

| Severity | Definition | Response |
|---|---|---|
| **P1 — Critical** | Production down or degraded; multiple sites/BUs affected; encryption confirmed; ERP/EHR/SCADA/EMR impacted; or data exfiltration suspected with regulated data | Full IR activation, all roles, exec updates every 2h, vendor engaged |
| **P2 — High** | Single BU/site or non-critical systems affected; encryption contained; no exfil evidence | IR Lead + relevant admins; exec updates every 4–8h |
| **P3 — Moderate** | Single host/workstation encrypted; isolated; no lateral movement confirmed | SOC + IT resolve; daily summary |
| **P4 — Low / Suspicious** | Precursor activity only (recon, staging, failed encrypt attempt); no file impact | Investigate, tune, document |

### 4.3 Triage Questions (Answer All)

- Is encryption **still in progress**? (Check for ongoing write bursts.)
- What is the **ransomware family**? (Ransom note, extension, binary strings, EDR classification, ID Ransomware / No More Ransom.)
- Is there a **ransom note with a TOR/portal URL and a deadline**? Note the countdown and stated price.
- Is there **evidence of exfiltration**? (Staging archives, egress volume, threat actor claim letter.)
- Are **backups intact and reachable**? Are they offline/immutable? When was the last *verified* restore?
- Is **AD/Entra compromised**? (Domain admins, service accounts, federation.)
- Are **backup servers, NAS, or Veeam/Commvault repos encrypted or offline**?
- Is the incident **contained** already, or is the actor still inside?
- Are there **second-stage payloads** (miner, rootkit, RAT) or a prior incident with the same TTPs?
- **Regulatory data** involved? (PII, PHI, PCI, IP, payroll.)

### 4.4 Immediate Enrichment

- Hash the ransom note, dropped binaries, and any archive files; look up in TI platforms.
- Check whether the family/actor has a known **free decryptor** or partial decryptor.
- Check whether the family has known **encryption-avoidance behavior** (skips small files, skips specific extensions, skips files open by a service).
- Verify **EDR telemetry retention window** — confirm you can still reach data from the suspected dwell-time start.

---

## 5. Phase 2 — Containment (Target: 1–6 hours for P1)

> **Order matters:** preserve → isolate → cut egress → cut lateral movement → lock identity. Do not restore before containment is verified.

### 5.1 Evidence Preservation (do first)

- Take **EDR memory capture** or full memory image on the first-affected host and any host suspected of being the entry point.
- Export **EDR process tree / timeline** for the affected host and its neighbors (7–30 days back).
- Snapshot VMs **before** any remediation where feasible (or at minimum record state).
- Capture disk images or at least `MFT`, `$LogFile`, `$UsnJrnl`, prefetch, Amcache, ShimCache, event logs, and the ransom note.
- Do **not** shut down hosts unless required — volatile data is lost on reboot.

### 5.
````

### prose run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 3000 · time: 29.8s · 100.7 tok/s · finish: length · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (706 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook for a mid-size company's SOC. Headings and bullets. Should be practical, thorough. Let me write a well-structured playbook.

Include: scope/prerequisites, severity classification, detection signals, triage, containment, eradication, recovery, evidence handling, communications, post-incident, appendices (contact tree, ransom decision framework, command phrases, checklists).

Let me write it with good depth but readable. Use markdown headings and bullets. Maybe some tables — tables are fine, but they said headings and bullets; I can use a couple of tables for severity matrix and comms cadence. Keep it mostly bullets.

Let me produce it.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** Security Operations Center (SOC)
**Applies to:** All production, corporate, OT/industrial, and cloud environments
**Review cycle:** Quarterly, or after any P1/P2 ransomware event
**Related playbooks:** Phishing, Malware/Beaconing, Business Continuity, Cyber Insurance

---

## 1. Scope, Roles, and Ground Rules

### 1.1 When this playbook activates
- Any confirmed encryption of files/data by an unknown process.
- Ransom note or attacker contact (email, portal, wallpaper change, share rename).
- Strong indicators: mass file extension changes, shadow copy deletion, unusual SMB traffic, data exfiltration alerts, or attacker presence claimed.
- Suspicion alone is enough to open an incident ticket — **do not wait for confirmation to declare.**

### 1.2 Core roles
- **Incident Commander (IC):** Senior SOC lead or IR manager. Owns decisions, timeline, and the "single voice" rule. Cannot be overridden by other stakeholders.
- **Technical Lead:** Hands-on-keyboard lead for forensics/containment.
- **Comms Lead:** IT/business liaison; drafts status updates so the IC stays technical.
- **Scribe/Log Keeper:** Maintains the incident timeline in a single document (critical for insurance, legal, and post-mortem).
- **Legal/Privacy Counsel:** Regulatory notification, breach analysis, ransom payment counsel.
- **Executive Sponsor:** CIO/CISO/CEO delegate; approves business-impact decisions (shutdowns, ransom, downtime).
- **Vendor Support:** EDR/AV vendor, backup vendor, forensic firm, MSP/MSSP, encryption recovery tooling.

### 1.3 Ground rules
- **Assume worst case until disproven:** encryption + exfiltration + domain-wide compromise.
- **Never reboot or power off a suspect host** before triage — RAM, encryption keys, and process artifacts are volatile.
- **Do not delete the ransom note** or rename files back until imaging is complete.
- **All decisions logged** with timestamp, decision-maker, and rationale.
- **One channel, one timeline:** a dedicated bridge/war room (e.g., `#ir-ransomware-YYYYMMDD`) with the Scribe as the only person editing the master timeline.

---

## 2. Severity Classification

| Level | Definition | Response |
|---|---|---|
| **P1 – Critical** | Production down, multiple sites/business units affected, or data confirmed exfiltrated with sensitive/regulated data | Full IR activation, IC assigned, exec briefed hourly, vendor forensics engaged |
| **P2 – High** | Single business unit or non-production impact; encryption contained; no confirmed exfil | IR activation, IC assigned, exec briefed every 4 hours |
| **P3 – Moderate** | Single host/workgroup; fast containment; no lateral spread | SOC-led, daily exec summary |
| **P4 – Low** | Isolated encrypted files, single user, recovered from backup quickly | Ticket + trend analysis |

**Escalate one level automatically if:** domain admin/Domain Controllers affected, ESXi/virtualization hosts encrypted, backup infrastructure encrypted or unreachable, OT/manufacturing line stopped, or patient/customer data confirmed in the exfil set.

---

## 3. Detection Signals

### 3.1 High-confidence indicators
- File extension changes (`*.locked`, `*.ryk`, `*.akira`, `*.lkcr`, random 5–8 char strings) across shared drives.
- Ransom note files in many directories (`README_TO_RESTORE.txt`, `restore_my_files.html`, `DECRYPT-*.txt`).
- Users reporting "all my files are unreadable" or missing recent work.
- Desktop wallpaper or logon banner replaced with attacker message.
- Ransom contact via email portal, leaked-site posting, or email to multiple execs.

### 3.2 Behavioral / EDR signals
- **Mass file writes:** >1,000 file modifications by a single process within minutes; high entropy writes.
- **Shadow copy deletion:** `vssadmin delete shadows /all`, `wmic shadowcopy delete`, `wbadmin delete catalog`.
- **Recon commands:** `whoami /all`, `net group "domain admins"`, `nltest`, `dsquery`, `systeminfo`, `netstat -an`, `nltest /dclist`.
- **Discovery/lateral tooling:** PsExec, `psexesvc`, WMI/CIM remote invocation, `winrs`, SMB admin shares (`C$`, `ADMIN$`), RDP bursts, `mimikatz`/`sekurlsa::logonpasswords`, `cd /d C:\` + `dir /s`.
- **Backup sabotage:** `vssadmin`, `bcdedit /set {default} recoveryenabled No`, deletion of backup catalogs, backup job failures, backup repo reformatting.
- **Encryption staging:** large volumes written to `C:\Windows\Temp`, `C:\PerfLogs`, `C:\ProgramData`, or a hidden folder before the encryption pass.
- **Ransomware-specific artifacts:** `@RecentFiles.vpdmf`, `@LongPath.vpdmf`, `@WcTest.txt`, `@VAC-*.vpdmf` (Veeam), `--.id` files, `info.hta`/`info.txt`.

### 3.3 Network signals
- SMB traffic spike between workstations (not just servers) — lateral movement.
- Large outbound transfers to unfamiliar ASNs/geo, or to a single external IP over 443/8443 (exfiltration).
- DNS to newly registered or DGA-looking domains; beaconing with jitter.
- RDP to servers from workstations; port 3389 exposed to internet.
- Unusual traffic on 445 between VLANs (segmentation failure).
- VPN logins from impossible locations, or legacy auth/VPN credential stuffing spikes.

### 3.4 Identity signals
- New or rarely used account performing admin actions.
- Service account interactive logon.
- Login failures followed by success (password spray/guessing).
- MFA disabled, MFA reset, or token theft indicators (logon from new ASN with valid session).
- Kerberoasting/TGT anomalies; Golden/Silver ticket indicators (ticket lifetime anomalies).
- Domain admin account created or password changed outside change window.
- GPO changes, new scheduled tasks, new local admin in `Administrators`.

### 3.5 Business/observability signals
- Application latency or timeouts; database or file-share performance collapse.
- Backup jobs failing, running long, or reporting "no change blocks."
- Endpoint agents going offline or showing "tamper protected"/"uninstalled."
- OT/SCADA HMI alarms; scanners, label printers, or line controllers unreachable.
- Help desk ticket surge from one site or department (early cluster signal).
- Monitoring/AV console showing multiple hosts in the same detection family within a short window.

### 3.6 Detection gaps to monitor (tune these)
- File servers without EDR agents (blind spot for the most common encryption target).
- NAS/SAN and object storage (often no agent) — rely on native audit logs.
- Backup infrastructure and its credentials.
- Non-Windows: Linux, ESXi, Kubernetes, SaaS (M365 SharePoint/OneDrive versioning as a "poor man's backup").
- Domain Controllers — often unmonitored and often the persistence anchor.

---

## 4. Triage (First 60 Minutes)

### 4.1 Open and stabilize
- Declare incident, assign IC, open the war room channel, start the timeline document.
- Confirm severity using §2; note that severity may be raised later.
- Freeze the scene: **do not remediate yet** unless spread is active.

### 4.2 Answer the eight triage questions
1. **What is encrypted?** Files, databases, VMs, shares, OT controllers, SaaS data?
2. **How much?** Count of hosts, shares, TB, business processes affected.
3. **When did encryption start?** First file modification timestamp, first ransom note, first user report.
4. **What is the family/variant?** Note extension, note text, file names, hashes. Use EDR telemetry, not just the note.
5. **How did they get in?** Phishing, VPN/Citrix, exposed RDP, third-party/vendor, unpatched VPN appliance, unpatched edge app, insider, trusted build pipeline.
6. **How did they move?** Which accounts, which hosts, which credentials, which trust relationships.
7. **Was data exfiltrated?** Volume, destination, and *what kind* of data (PII, PHI, IP, source code, financial).
8. **Is persistence established?** Scheduled tasks, services, GPOs, startup folders, WMI subscriptions, SSH keys, cloud app consents, service principals.

### 4.3 Immediate technical triage actions
- Capture **patient zero** first (earliest encrypted/infected host) — this is the highest-value host.
- Pull EDR process tree for the encryption event: parent → child, command lines, user context, network connections.
- Identify the **account(s) used** for the encryption/lateral movement; note if it was a privileged or service account.
- Check **Domain Controllers** for compromise and for GPO-based deployment of the encryptor.
- Check **backup infrastructure**: are backups online, offline, immutable, air-gapped, and *not* reachable with the compromised credentials?
- Verify **backup recency**: last successful job, last verified restore, and RPO actually achievable.
- Confirm whether **the encryptor is still running** (active encryption = containment is urgent).
- Search for the **initial access artifact** (email, logon, exploit, CVE) across the fleet, not just one host.

### 4.4 Volatile data capture (before any reboot)
- Memory image (RAM) if tooling allows — keys, injected code, and network artifacts live here.
- `netstat`/connection table, running processes, loaded drivers, handles.
- EDR full telemetry export for the affected host and the 30 days prior.
- Screenshot of the ransom note and desktop; photo of physical console for OT/kiosk machines.

### 4.5 Triage output
Produce a one-page **"Incident Snapshot"**: severity, scope, family, entry vector, exfil status, backup status, and the top three unknowns. This becomes the basis for the first exec update.

---

## 5. Containment

### 5.1 Containment decision framework
Containment aggressiveness should scale with whether encryption is still active:

- **Active encryption, single host:** isolate that host only.
- **Active encryption, multiple hosts:** isolate by subnet/VLAN or segment; block SMB at the boundary.
- **Active encryption, domain-wide or DCs involved:** full containment mode (§5.3).
- **Encryption finished, attacker still present:** isolate + credential reset + persistence hunt.
- **Encryption finished, no attacker presence found:** lighter containment; focus on eradication and hardening.

### 5.2 Host-level containment
- Network-isolate affected hosts via EDR (preferred) rather than pulling cables.
- **Preserve, don't power off.** If a host must be rebooted, image it first.
- Suspend (don't stop) suspicious services and scheduled tasks initially — stopping can destroy artifacts.
- Disable the compromised user account(s) and any service accounts used laterally.
- Revoke active sessions/tokens (e.g., M365 session revoke, VPN session kill, Kerberos ticket reset).

### 5.3 Network and identity containment
- Block SMB (445) between user VLANs and servers where operationally tolerable.
- Restrict outbound internet from servers except via proxy/allowlist.
- Block or sinkhole known C2 domains/IPs at DNS, firewall, and proxy.
- Disable exposed RDP/VPN paths not needed for the response; temporarily allowlist responder IPs.
- **Reset credentials in this order:** (1) encryption-time account, (2) all accounts that authenticated to affected hosts, (3) domain admins, (4) service accounts, (5) local admin passwords, (6) any credential stored in a script, GPP, or plaintext file.
- Rotate any secrets reachable from a compromised host: API keys, connection strings, SSH keys, cloud service principal secrets, backup console creds.
- Assume **krbtgt** compromise if DCs were touched — plan for a double krbtgt password reset.

### 5.4 Protect what's left (do this before recovery)
- **Take a fresh backup or snapshot** of known-good systems *before* restoration begins.
- Verify the backup set is clean: check file counts, sample-open files, check for encrypted extensions inside backups.
- Confirm backup immutability/air-gap is active; if backups were reachable
````

### think run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 1076 · time: 7.57s · 142.1 tok/s · finish: stop · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (656 chars)</summary>

````text
Write swept AABB: standard entry/exit slabs, handle zero velocity, return t in [0,1] or None.

Let me write carefully.

mover (x,y,w,h), velocity (vx,vy) displacement over step, target (x,y,w,h).

Expand target by mover size: Minkowski sum. Then ray from mover's position (top-left corner) against expanded box.

Standard slab approach:

inv = 1/v if v != 0 else inf.
t1 = (expanded_min - p) * inv, t2 = (expanded_max - p)*inv, swap if needed.
tmin = max(t1x,t1y), tmax = min(t2x,t2y).
if tmin > tmax or tmax < 0 or tmin >= 1: None.
if tmin < 0: return 0.0 (already overlapping)
return tmin.

Also handle touching edge: if tmin==0 fine.

Brief explanation.
````

</details>

**Output**

````text
## Idea

Swept AABB = ray cast against a Minkowski-summed box.

1. **Expand** the target by the mover's size (Minkowski sum). Now the mover can be treated as a point at its top-left corner.
2. **Ray-cast** that point along `velocity` against the expanded box using the slab method: for each axis compute entry/exit times, intersect the intervals.
3. `tmin = max(entry_x, entry_y)`, `tmax = min(exit_x, exit_y)`. Contact exists if `tmin <= tmax`, `tmax >= 0` (not behind), `tmin <= 1` (not past the step). If `tmin < 0` the boxes already overlap → contact at `t = 0`.
4. Zero velocity on an axis → that axis never blocks (use ±inf), which correctly makes motion along a wall slide instead of sticking.

## Code

```python
def swept_aabb(mover, velocity, target):
    """
    Boxes are (x, y, w, h) with x,y = top-left (or bottom-left; consistent
    convention is all that matters).

    mover  : (x, y, w, h)
    velocity: (dx, dy) total displacement for this step
    target : (x, y, w, h)

    Returns the earliest contact time t in [0, 1] (fraction of the step),
    or None if no contact during this step.
    """
    mx, my, mw, mh = mover
    tx, ty, tw, th = target
    dx, dy = velocity

    # Minkowski-expand target by mover size; mover becomes a point at (mx, my).
    ex, ey = tx - mw, ty - mh
    ex2, ey2 = ex + tw, ey + th

    # Per-axis slab entry/exit times.
    tmin = 0.0
    tmax = 1.0

    for p, v, lo, hi in ((mx, dx, ex, ex2), (my, dy, ey, ey2)):
        if v == 0.0:
            # Point must already be inside this slab, else never hits.
            if p < lo or p > hi:
                return None
            continue
        inv = 1.0 / v
        t1 = (lo - p) * inv
        t2 = (hi - p) * inv
        if t1 > t2:
            t1, t2 = t2, t1
        tmin = max(tmin, t1)
        tmax = min(tmax, t2)
        if tmin > tmax:
            return None

    # tmax < 0  -> target entirely behind
    # tmin > 1  -> contact beyond this step
    if tmax < 0.0 or tmin > 1.0:
        return None

    return max(tmin, 0.0)   # 0.0 if already overlapping
```

## Notes

- **Already overlapping** returns `0.0`. If you'd rather ignore initial overlap (common when resolving axis-by-axis), add a separate overlap test and return `None` instead.
- **Edge-touching** counts as contact (`tmin == 0`), which can cause false "hits" when sliding flush against a wall. A common fix is to shrink the expanded box by a small epsilon, or to require `tmin > 0` and handle the resting case separately.
- Typical platformer use: call it twice (X-only velocity, then Y-only velocity) so walls let you slide and floors stop you cleanly, rather than resolving both axes in one sweep.
- `tmin` is the exact collision time; advance with `pos += velocity * t`, then repeat the sweep with the remaining time for multi-step resolution.
````

### think run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 1600 · time: 9.68s · 165.2 tok/s · finish: stop · params: max_tokens=3000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (1733 chars)</summary>

````text
Write swept AABB using slab method with Minkowski expansion.

Standard implementation: expand target by mover's size, ray from mover position with velocity, find entry/exit times.

Handle edge cases: zero velocity, overlapping at t=0, touching.

Let me write carefully.

def swept_aabb(mover, velocity, target):
  mx,my,mw,mh = mover; tx,ty,tw,th = target; vx,vy = velocity
  # Minkowski: expand target
  ex, ey, ew, eh = tx-mw, ty-mh, tw+mw, th+mh
  # ray origin = mover pos, dir = velocity
  # entry/exit
  if vx == 0:
    if mx < ex or mx >= ex+ew: return None  # careful with touching
    tmin_x = -inf; tmax_x = inf
  else:
    t1 = (ex-mx)/vx; t2 = (ex+ew-mx)/vx; swap; tmin_x=t1; tmax_x=t2
  similar y
  tmin = max, tmax = min
  if tmin > tmax: None
  if tmin < 0: None (unless tmax>0? if already overlapping, tmin<0, tmax>0 → contact at t=0? Typically return 0 if tmax>=0 and tmin<=0)
  return clamp(tmin,0,1) if tmin<=1 else None

For initial overlap: return 0.0.

Touching case: if mover exactly adjacent, ex-mx could be 0 → t=0. With vx>0 and mx==ex, t1=0, fine. With vx<0 and mx==ex+ew, t=0 too. Good.

Edge: vx==0 and mx strictly inside [ex, ex+ew] → x slab always overlapping. If mx == ex+ew exactly with vx==0 → ambiguous, treat as touching → t=0? Use inclusive: if mx <= ex or mx >= ex+ew: None. That means mx==ex → None, but that's touching. Hmm. Better: treat as overlap only if strictly inside; if exactly on boundary, contact at t=0. Let's do: if ex <= mx <= ex+ew: always overlapping (tmin_x=-inf) else None. That includes boundaries → tmin from y only, and if tmin<0 clamp to 0. That gives 0 for touching which is reasonable.

Also handle tmin>tmax → None, and tmin>1 → None.

Write code with brief explanation.
````

</details>

**Output**

````text
## Explanation

Use the **Minkowski (expanded-box) trick**: grow the target by the mover's width/height, then treat the mover as a *point* traveling along a ray from `mover.pos` in direction `velocity`. First contact is the first ray hit against the expanded box.

For each axis compute the slab entry/exit times `t = (box_edge - pos) / v`:

- `tmin = max(entry_x, entry_y)`, `tmax = min(exit_x, exit_y)`
- No hit if `tmin > tmax` (slabs disjoint), or `tmin > 1` (too far), or `tmax < 0` (behind).
- If `tmin < 0 <= tmax` the boxes already overlap/touch → contact at `t = 0`.
- Zero velocity on an axis = infinite slab, handled as a static overlap test on that axis.

The returned `t` is a fraction of the frame: `new_pos = mover.pos + velocity * t`.

```python
import math

def swept_aabb(mover, velocity, target):
    """
    Swept AABB test.

    mover  : (x, y, w, h)  moving box (x,y = top-left)
    velocity: (vx, vy)     displacement over the whole step (t=1)
    target : (x, y, w, h)  static box

    Returns the contact time t in [0, 1], or None if no contact this step.
    Contact position = (mover.x + vx*t, mover.y + vy*t).
    """
    mx, my, mw, mh = mover
    tx, ty, tw, th = target
    vx, vy = velocity

    # Minkowski-expand target by mover's size; mover becomes a point.
    ex, ey = tx - mw, ty - mh
    ew, eh = tw + mw, th + mh

    EPS = 1e-12
    tmin, tmax = -math.inf, math.inf

    # X axis slab
    if abs(vx) < EPS:
        if not (ex <= mx <= ex + ew):
            return None                      # never overlaps in x
    else:
        t1 = (ex - mx) / vx
        t2 = (ex + ew - mx) / vx
        if t1 > t2:
            t1, t2 = t2, t1
        tmin = max(tmin, t1)
        tmax = min(tmax, t2)

    # Y axis slab
    if abs(vy) < EPS:
        if not (ey <= my <= ey + eh):
            return None
    else:
        t1 = (ey - my) / vy
        t2 = (ey + eh - my) / vy
        if t1 > t2:
            t1, t2 = t2, t1
        tmin = max(tmin, t1)
        tmax = min(tmax, t2)

    if tmin > tmax:
        return None                          # slabs miss entirely
    if tmin > 1.0:
        return None                          # contact happens after this step
    if tmax < 0.0:
        return None                          # target is behind the motion

    return max(0.0, min(tmin, 1.0))          # already touching -> 0.0
```

Quick sanity checks:

```python
m = (0, 0, 10, 10)
print(swept_aabb(m, (20, 0), (25, 0, 10, 10)))   # 0.75  (hits at x=15)
print(swept_aabb(m, (20, 0), (30, 0, 10, 10)))   # None  (passes over gap)
print(swept_aabb(m, (0, 5),  (5, 10, 10, 10)))   # 0.0   (already touching)
print(swept_aabb(m, (20, 0), (5, 5, 10, 10)))    # 0.0   (already overlapping)
```

**Tip for platformers:** call it once for the full velocity, move to the contact point, then re-run with the remaining time `(1 - t)` against the same target (and other targets) to handle sliding along walls; iterate a couple of times to avoid tunneling through corners.
````

### conc3 run=0 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 2000 · time: 12.93s · 154.7 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (140 chars)</summary>

````text
Write a single-file HTML platformer: tilemap, collision detection, coins, patrolling enemies, HUD, acceleration, jump. Output only the code.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center}
  canvas{background:#87ceeb;box-shadow:0 0 20px #000}
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// ---------- Level map ----------
// # ground, B brick, C coin, E enemy, P player spawn, . empty
const MAP = [
"................................................................",
"................................................................",
"................................................................",
"..............C..................C.............................",
".............BBB..............BBBBB...........................",
".......................C.....................C....C...........",
".....................BBBBB..............BBBBBBBBBBBB.........",
"........C..............................................C.....",
".......BBB.....C.....................C................BBB....",
"..............BBB........E..........BBB......................",
"........................BBB..................................",
"....P........C........................C..............E.......C",
"..BBBB......BBB..........BBBB.......BBBBB...........BBBBBBBBB",
"..................E...........................................",
"##########..###########....#############..####################",
"##########..###########....#############..####################"
];
const COLS = MAP[0].length, ROWS = MAP.length;

const solid = (cx, cy) => {
  if (cx < 0 || cx >= COLS) return true;
  if (cy < 0 || cy >= ROWS) return false;
  const ch = MAP[cy][cx];
  return ch === "#" || ch === "B";
};

// ---------- Entities ----------
const player = {
  x: 0, y: 0, w: 24, h: 30,
  vx: 0, vy: 0,
  speed: 0.5, maxSpeed: 4, friction: 0.82,
  jump: -10.5, gravity: 0.5,
  grounded: false, facing: 1,
  invuln: 0
};

let coins = [], enemies = [];
let score = 0, lives = 3, gameOver = false, won = false;

function buildLevel() {
  coins = []; enemies = [];
  for (let y = 0; y < ROWS; y++) {
    for (let x = 0; x < COLS; x++) {
      const ch = MAP[y][x];
      if (ch === "C") { coins.push({ x: x*TILE+8, y: y*TILE+8, w: 16, h: 16, taken: false, t: Math.random()*6 }); MAP[y] = MAP[y].slice(0,x)+"."+MAP[y].slice(x+1); }
      else if (ch === "E") { enemies.push({ x: x*TILE+4, y: y*TILE+4, w: 24, h: 28, vx: 1, dead: false, deadT: 0 }); MAP[y] = MAP[y].slice(0,x)+"."+MAP[y].slice(x+1); }
      else if (ch === "P") { player.x = x*TILE+4; player.y = y*TILE+2; MAP[y] = MAP[y].slice(0,x)+"."+MAP[y].slice(x+1); }
    }
  }
  player.vx = player.vy = 0;
}

// rebuild mutable map rows
let mapRows;
function resetMap() { mapRows = MAP.slice(); }

// ---------- Input ----------
const keys = {};
addEventListener("keydown", e => {
  keys[e.code] = true;
  if (["ArrowUp","ArrowDown","Space"].includes(e.code)) e.preventDefault();
  if ((e.code === "KeyR") && (gameOver || won)) restart();
});
addEventListener("keyup", e => keys[e.code] = false);

function restart() {
  resetMap(); buildLevel();
  score = 0; lives = 3; gameOver = false; won = false;
  player.invuln = 0;
}

// ---------- Physics helpers ----------
function moveAndCollide(ent) {
  ent.grounded = false;
  // Horizontal
  ent.x += ent.vx;
  if (ent.vx > 0) {
    const rx = Math.floor((ent.x + ent.w) / TILE);
    for (let cy = Math.floor(ent.y / TILE); cy <= Math.floor((ent.y + ent.h - 1) / TILE); cy++)
      if (solid(rx, cy)) { ent.x = rx*TILE - ent.w; ent.vx = 0; break; }
  } else if (ent.vx < 0) {
    const rx = Math.floor(ent.x / TILE);
    for (let cy = Math.floor(ent.y / TILE); cy <= Math.floor((ent.y + ent.h - 1) / TILE); cy++)
      if (solid(rx, cy)) { ent.x = (rx+1)*TILE; ent.vx = 0; break; }
  }
  // Vertical
  ent.y += ent.vy;
  if (ent.vy > 0) {
    const ry = Math.floor((ent.y + ent.h) / TILE);
    for (let cx = Math.floor(ent.x / TILE); cx <= Math.floor((ent.x + ent.w - 1) / TILE); cx++)
      if (solid(cx, ry)) { ent.y = ry*TILE - ent.h; ent.vy = 0; ent.grounded = true; break; }
  } else if (ent.vy < 0) {
    const ry = Math.floor(ent.y / TILE);
    for (let cx = Math.floor(ent.x / TILE); cx <= Math.floor((ent.x + ent.w - 1) / TILE); cx++)
      if (solid(cx, ry)) { ent.y = (ry+1)*TILE; ent.vy = 0; break; }
  }
}

const overlap = (a, b) =>
  a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;

// ---------- Update ----------
function update() {
  if (gameOver || won) return;

  // Player movement with acceleration
  if (keys.ArrowLeft || keys.KeyA) { player.vx -= player.speed; player.facing = -1; }
  if (keys.ArrowRight || keys.KeyD) { player.vx += player.speed; player.facing = 1; }
  if (!(keys.ArrowLeft || keys.KeyA || keys.ArrowRight || keys.KeyD)) player.vx *= player.friction;
  player.vx = Math.max(-player.maxSpeed, Math.min(player.maxSpeed, player.vx));
  if (Math.abs(player.vx) < 0.05) player.vx = 0;

  if ((keys.ArrowUp || keys.Space || keys.KeyW) && player.grounded) {
    player.vy = player.jump;
    player.grounded = false;
  }
  // variable jump height
  if (!(keys.ArrowUp || keys.Space || keys.KeyW) && player.vy < -4) player.vy = -4;

  player.vy += player.gravity;
  if (player.vy > 12) player.vy = 12;

  moveAndCollide(player);

  if (player.invuln > 0) player.invuln--;

  // Fell off map
  if (player.y > ROWS * TILE + 100) hurt(true);

  // Coins
  for (const c of coins) {
    if (!c.taken && overlap(player, c)) { c.taken = true; score += 100; }
    c.t++;
  }

  // Enemies
  for (const e of enemies) {
    if (e.dead) { e.deadT++; continue; }
    e.vx = e.stun ? 0 : e.vx;
    // patrol: turn at walls or ledges
    const aheadX = e.vx > 0 ? e.x + e.w + 2 : e.x - 2;
    const aheadCx = Math.floor(aheadX / TILE);
    const footCy = Math.floor((e.y + e.h + 2) / TILE);
    const wallCx = Math
````

### conc3 run=1 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 2000 · time: 31.46s · 63.6 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (551 chars)</summary>

````text
The user wants a detailed ransomware incident response playbook. Let me write a comprehensive, well-structured document with headings and bullets. Include phases: detection, triage, containment, eradication, recovery, evidence handling, communications, plus appendices (severity matrix, checklists, roles, ransom decision, lessons learned). Make it practical for a mid-size company SOC (~maybe 200-2000 employees, limited staff). Include specific commands/tool hints generically, timelines, decision gates.

Let me produce a thorough but readable doc.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook

**Owner:** Security Operations Center (SOC)
**Applies to:** All production systems, endpoints, servers, cloud workloads, and network-attached storage
**Review cadence:** Quarterly, or after every Severity 1/2 incident and tabletop exercise
**Related documents:** IR Plan, Backup & Retention Policy, Business Impact Analysis, Vendor Contact Sheet, Comms Templates

---

## 1. Scope, Assumptions, and Operating Principles

### 1.1 What "ransomware" means here
- **Classic encryption ransomware** — files/folders encrypted, ransom note dropped (LockBit, BlackCat/ALPHV, Akira, Cl0p, Royal, etc.)
- **Double/triple extortion** — data stolen before encryption; leak-site pressure
- **Encryption without access** — hypervisor/VM-level encryption, NAS/SAN shares, backup-target encryption
- **Non-encrypting disruption** — hypervisor deletion/shutdown, DB wiping, "wiper" variants
- **Partial/failed encryption** — interrupted attack, encrypted subset of estate

### 1.2 Operating principles
- **Contain before you understand.** Speed of containment beats completeness of forensics.
- **Preserve, don't remediate, first.** Never reimage a host until imaging is done.
- **Assume worst-case identity.** Treat all domain admin credentials as compromised until proven otherwise.
- **Assume the backups are in scope.** Verify backup integrity before trusting it.
- **Assume data was stolen.** Exfiltration is the default hypothesis, not the exception.
- **The SOC leads; the business decides.** IR recommends; the Incident Command structure owns business trade-offs (downtime vs. ransom vs. restore effort).
- **Write everything down.** Timestamped IR log from minute one — it becomes the post-incident report, the insurer's file, and the legal record.

### 1.3 Pre-conditions (should be true before day one of an incident)
- Out-of-band communication channel exists (Teams/Slack alternative + phone tree + SMS bridge).
- Console/iLO/iDRAC/IPMI access to servers independent of the LAN/AD.
- Immutable/offline backup copies with a documented restore runbook and tested RTO.
- Cyber insurance policy, deductible, and panel counsel/forensics contacts on file.
- Asset inventory with criticality tiers (Tier 0/1/2/3) and owners.
- EDR deployed with ≥ 90-day retention and ransomware-specific policy set.

---

## 2. Roles and Incident Command Structure

| Role | Who | Responsibility |
|---|---|---|
| **Incident Commander (IC)** | SOC Manager or IR Lead | Single decision owner; runs the incident; declares phases; owns the IR log |
| **Deputy IC / Scribe** | Senior Analyst | Records timeline, actions, decisions, evidence; maintains the running log |
| **Technical Lead (Detection/Triage)** | SOC Shift Lead | Scoping, signal validation, host triage |
| **Containment Lead** | Systems/Infra Lead | Network isolation, AD/identity actions, segment shutdown |
| **Eradication Lead** | Systems/Endpoint Engineering | Rebuilds, patching, hardening, cleanup |
| **Recovery Lead** | Service/Platform Owner | Restore sequencing, application validation |
| **Data/Backup Lead** | Storage/Backup Admin | Backup verification, restore orchestration, integrity checks |
| **Forensics Lead** | SOC Analyst / DFIR | Evidence acquisition, chain of custody, timeline |
| **Comms Lead** | Corporate Comms / PMO | Internal, customer, exec, board, PR messaging |
| **Legal/Privacy** | Counsel / Privacy Officer | Contractual notices, regulator notification, privilege |
| **Vendor Liaison** | Procurement / IT Lead | Ransomware vendor, MSP, forensics firm, insurer |
| **Business Owner (per system)** | Application Owner | Acceptance testing, go-live sign-off |

### 2.1 Standing rules
- **One IC.** Escalate disagreement to IC; IC decides.
- **Two-deep on destructive actions.** Anything irreversible (rebuild, format, restore-over, shutdown, payment) requires IC approval + a second pair of eyes.
- **Bridge discipline.** 30-minute status calls during active containment; hourly thereafter. Written updates in the incident channel, not just verbal.
- **Shift handover.** Outgoing shift lead briefs incoming lead in writing using the IR log; no tribal knowledge transfer.

---

## 3. Phase 0 — Detection Signals

### 3.1 High-fidelity, near-certain signals
- Ransomware note file(s) on file shares/workstations (`*_README.txt`, `restore-*.txt`, `.txt` in many directories).
- New/unknown file extensions across a share or endpoint (`*.abcd`, `.akira`, `.locked`, `.clop`, `.qcop`, etc.).
- EDR alert: mass file writes/renames by a single process above threshold.
- Shadow/backup copy deletion (`vssadmin delete shadows`, `wmic shadowcopy delete`, `wbadmin delete catalog`).
- Endpoint reporting "encrypted" state or boot failure with unknown volume.
- Hypervisor/VM admin reporting VMs offline, VM files unreadable, or ESXi datastore inaccessible.
- Backup job failures or "no restore point found" for the last N days.
- Users reporting shared drives empty, slow, or full of odd filenames.

### 3.2 Behavioral / precursor signals (the good ones)
- **EDR:**
  - `vssadmin`, `wmic`, `bcdedit`, `cipher /w`, `wevtutil cl`, `del /f /s /q`, `net stop`, `taskkill`, `sc.exe` from `cmd.exe`/`powershell.exe` spawned by Office or a browser.
  - `certutil`, `bitsadmin`, `msiexec`, `rundll32`, `regsvr32`, `mshta`, `installutil` — LOLBin download/execute.
  - LSASS access by non-system process (`lsass.exe` handle open, credential dumper signature).
  - Suspicious Office child process (Winword → cmd/powershell/wscript).
  - Mass file modification heuristics (>X files in >Y directories in Z minutes).
  - Ransomware-specific behavioral signatures (entropy spike + rename pattern).
  - Tamper attempts: EDR service stop, driver unload, policy change, agent uninstall.
- **Identity / AD:**
  - Impossible-travel or new-AS-RoR logons; anomalous service account logon times.
  - New domain admin, new group membership, new SPN, Kerberoasting patterns.
  - Mass password resets, DSRM/DirSync anomalies, Entra ID risky-user escalations.
  - MFA fatigue prompts / MFA disable events; legacy auth spikes.
  - Replication/metadata sync anomalies (if cloud-integrated).
- **Network:**
  - SMBv1 in use; large east-west SMB flows between unrelated hosts.
  - Beaconing/Jitter, DNS tunneling, unusual outbound to rare ASNs/new TLDs.
  - RDP exposure on 3389 to the internet; VPN spike outside business hours.
  - Firewall/VPN logon from a new IP or new geo for a service account.
  - Tor/I2P/proxy category traffic; known-bad ASN ranges.
  - Sudden large outbound transfer (exfiltration candidate) — bytes-out ratio anomaly.
- **Endpoint/system:**
  - CPU/disk spikes at 2–5 a.m. with no batch job scheduled.
  - Endpoint offline/heartbeat loss clusters (isolation or shutdown).
  - Patch drift or agent version drift on affected hosts.
- **Backup/storage:**
  - Backup window overruns, agent failures, repository full, immutability lock errors.
  - Snapshot count collapse on arrays/NAS.
  - Antivirus/Defender definition staleness on file servers.
- **Threat intel / external:**
  - Peer sector alert (ISAC, vendor bulletin) on the same variant or CVE.
  - C2 IP/domain hits from watchlists; leak-site mentions of the org.
  - CVE published for an internet-facing product in the stack (e.g., VPN, file transfer, ERP, edge devices).

### 3.3 Detection quality gates (SOC hygiene)
- Every ransomware-relevant alert has a documented triage runbook and an owner.
- Monthly review: which signals fired, which were false
````

### conc3 run=2 (LM Studio Splash 1.9.3 + DFlash2, 200K context)

tokens: 2000 · time: 12.78s · 156.5 tok/s · finish: length · params: max_tokens=2000, temperature=0.6, top_p=0.95, top_k=20

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (113 chars)</summary>

````text
Write a single-file HTML canvas platformer with tiles, coins, patrolling enemies, acceleration, gravity, and HUD.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Canvas Platformer</title>
<style>
  html,body{margin:0;height:100%;background:#111;display:flex;align-items:center;justify-content:center}
  canvas{background:#87ceeb;box-shadow:0 0 20px #000}
</style>
</head>
<body>
<canvas id="game" width="960" height="540"></canvas>
<script>
"use strict";
const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const TILE = 32;

// ---- Tile map (# ground, = platform, C coin, E enemy spawn) ----
const MAP = [
"................................................",
"................................................",
"................C...............................",
"..............=====....................C........",
"................................=====...........",
"........C....................C..................",
".......=====................................====",
"................................................",
"..C.................C..C....................C...",
".====...........==========..........====........",
"................................................",
".....E...................E................E.....",
"######..######..################..##############",
"###############################################"
];
const ROWS = MAP.length, COLS = MAP[0].length;
const WORLD_W = COLS * TILE, WORLD_H = ROWS * TILE;

let coins = [], enemies = [];
function buildLevel(){
  coins = []; enemies = [];
  for(let r=0;r<ROWS;r++)for(let c=0;c<COLS;c++){
    const ch = MAP[r][c];
    if(ch==="C") coins.push({x:c*TILE+8,y:r*TILE+8,w:16,h:16,got:false,bob:Math.random()*6});
    if(ch==="E") enemies.push({x:c*TILE,y:r*TILE+8,w:26,h:24,vx:60,dir:1,minX:(c-3)*TILE,maxX:(c+3)*TILE+TILE,alive:true});
  }
}
buildLevel();

function tileAt(cx,cy){
  if(cx<0||cx>=COLS) return "#";
  if(cy<0||cy>=ROWS) return ".";
  return MAP[cy][cx];
}
const solid = ch => ch==="#"||ch==="=";

// ---- Input ----
const keys = {};
addEventListener("keydown", e=>{ keys[e.code]=true; if(e.code==="Space"||e.code.startsWith("Arrow")) e.preventDefault(); });
addEventListener("keyup",   e=>{ keys[e.code]=false; });

// ---- Player ----
const player = {
  x: 64, y: 300, w: 24, h: 30,
  vx: 0, vy: 0,
  accel: 900, friction: 700, maxSpeed: 220,
  jump: -420, gravity: 1100,
  onGround: false, coyote: 0, facing: 1
};

let score = 0, camX = 0, camY = 0, gameOver = false, won = false;

function moveAndCollide(e, dt){
  // horizontal
  e.x += e.vx * dt;
  let left = Math.floor(e.x / TILE), right = Math.floor((e.x + e.w - 0.01) / TILE);
  let top = Math.floor(e.y / TILE), bottom = Math.floor((e.y + e.h - 0.01) / TILE);
  for(let r=top;r<=bottom;r++){
    if(e.vx > 0 && solid(tileAt(right,r))){ e.x = right*TILE - e.w; e.vx = 0; break; }
    if(e.vx < 0 && solid(tileAt(left,r))){ e.x = (left+1)*TILE; e.vx = 0; break; }
  }
  // vertical
  e.y += e.vy * dt;
  left = Math.floor(e.x / TILE); right = Math.floor((e.x + e.w - 0.01) / TILE);
  top = Math.floor(e.y / TILE); bottom = Math.floor((e.y + e.h - 0.01) / TILE);
  let landed = false;
  for(let c=left;c<=right;c++){
    if(e.vy > 0 && solid(tileAt(c,bottom))){ e.y = bottom*TILE - e.h; e.vy = 0; landed = true; break; }
    if(e.vy < 0 && solid(tileAt(c,top))){ e.y = (top+1)*TILE; e.vy = 0; break; }
  }
  return landed;
}

function reset(){
  player.x=64; player.y=300; player.vx=0; player.vy=0;
  score=0; gameOver=false; won=false;
  buildLevel();
}

function update(dt){
  if(gameOver){
    if(keys["KeyR"]) reset();
    return;
  }

  // movement
  const acc = player.accel;
  if(keys["ArrowLeft"]||keys["KeyA"]){ player.vx -= acc*dt; player.facing=-1; }
  else if(keys["ArrowRight"]||keys["KeyD"]){ player.vx += acc*dt; player.facing=1; }
  else {
    // friction
    if(player.vx>0) player.vx = Math.max(0, player.vx - player.friction*dt);
    else player.vx = Math.min(0, player.vx + player.friction*dt);
  }
  player.vx = Math.max(-player.maxSpeed, Math.min(player.maxSpeed, player.vx));

  // jump w/ coyote time
  if(player.onGround) player.coyote = 0.1; else player.coyote -= dt;
  if((keys["Space"]||keys["ArrowUp"]||keys["KeyW"]) && player.coyote>0){
    player.vy = player.jump;
    player.coyote = 0;
    player.onGround = false;
  }
  if(!(keys["Space"]||keys["ArrowUp"]||keys["KeyW"]) && player.vy < -150)
    player.vy = -150; // variable jump height

  player.vy += player.gravity*dt;
  player.vy = Math.min(player.vy, 600);

  player.onGround = moveAndCollide(player, dt);

  // fell off world
  if(player.y > WORLD_H + 100){ gameOver = true; }

  // coins
  for(const c of coins){
    if(c.got) continue;
    c.bob += dt*4;
    if(player.x < c.x+c.w && player.x+player.w > c.x &&
       player.y < c.y+c.h && player.y+player.h > c.y){
      c.got = true; score += 10;
    }
  }
  if(coins.every(c=>c.got)) won = true;

  // enemies
  for(const e of enemies){
    if(!e.alive) continue;
    e.vx = 60*e.dir;
    e.vy += player.gravity*dt;
    e.vy = Math.min(e.vy, 600);
    const beforeX = e.x;
    moveAndCollide(e, dt);
    if(e.vx === 0) e.dir *= -1; // hit wall
    // patrol bounds / ledge check
    const aheadX = e.dir>0 ? e.x+e.w+2 : e.x-2;
    const belowC = Math.floor(aheadX/TILE);
    const belowR = Math.floor((e.y+e.h+2)/TILE);
    if(!solid(tileAt(belowC,belowR))) e.dir *= -1;
    if(e.x < e.minX || e.x+e.w > e.maxX+TILE) e.dir *= -1;

    // player collision
    if(player.x < e.x+e.w && player.x+player.w > e.x &&
       player.y < e.y+e.h && player.y+player.h > e.y){
      if(player.vy > 0 && player.y + player.h - e.y < 14){
        e.alive = false; score += 25; player.vy = -260; // bounce
      } else {
        gameOver = true;
      }
    }
  }

  // camera
  camX = Math.max(0, Math.min(W
````
