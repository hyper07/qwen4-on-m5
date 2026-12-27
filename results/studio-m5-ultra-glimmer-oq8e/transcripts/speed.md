# Speed-test transcripts: studio-m5-ultra-glimmer-oq8e

| # | Entry |
|---:|---|
| 1 | [code run=0 (Splash + DFlash2 (Meta BF16 assistant draft))](#code-run0-splash--dflash2-meta-bf16-assistant-draft) |
| 2 | [code run=1 (Splash + DFlash2 (Meta BF16 assistant draft))](#code-run1-splash--dflash2-meta-bf16-assistant-draft) |
| 3 | [prose run=0 (Splash + DFlash2 (Meta BF16 assistant draft))](#prose-run0-splash--dflash2-meta-bf16-assistant-draft) |
| 4 | [prose run=1 (Splash + DFlash2 (Meta BF16 assistant draft))](#prose-run1-splash--dflash2-meta-bf16-assistant-draft) |
| 5 | [think run=0 (Splash + DFlash2 (Meta BF16 assistant draft))](#think-run0-splash--dflash2-meta-bf16-assistant-draft) |
| 6 | [think run=1 (Splash + DFlash2 (Meta BF16 assistant draft))](#think-run1-splash--dflash2-meta-bf16-assistant-draft) |
| 7 | [conc3 run=0 (Splash + DFlash2 (Meta BF16 assistant draft))](#conc3-run0-splash--dflash2-meta-bf16-assistant-draft) |
| 8 | [conc3 run=1 (Splash + DFlash2 (Meta BF16 assistant draft))](#conc3-run1-splash--dflash2-meta-bf16-assistant-draft) |
| 9 | [conc3 run=2 (Splash + DFlash2 (Meta BF16 assistant draft))](#conc3-run2-splash--dflash2-meta-bf16-assistant-draft) |

### code run=0 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 3000 · time: 17.7s · 169.5 tok/s · finish: length · params: max_tokens=3000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (211 chars)</summary>

````text
Write complete single-file HTML5 canvas 2D platformer: player movement acceleration, jumping gravity, tile-map collisions, collectible coins, enemies patrol, score HUD. Output only code.

Need produce HTML file.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
<title>Tile Platformer</title>
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body { width:100%; height:100%; background:#0b1020; overflow:hidden; font-family: 'Segoe UI', Arial, sans-serif; }
  #wrap { position:relative; width:100vw; height:100vh; display:flex; align-items:center; justify-content:center; background: radial-gradient(ellipse at center, #162040 0%, #0b1020 70%); }
  canvas { display:block; background:#87ceeb; border-radius:8px; box-shadow:0 20px 60px rgba(0,0,0,.6), 0 0 0 4px #1e2a4a; max-width:100vw; max-height:100vh; }
  #overlay {
    position:absolute; left:50%; top:50%; transform:translate(-50%,-50%);
    background:rgba(10,15,35,.92); color:#fff; padding:28px 36px; border-radius:16px;
    text-align:center; border:2px solid #ffd93d; box-shadow:0 20px 50px rgba(0,0,0,.7);
    z-index:10; max-width:90vw; pointer-events:none;
  }
  #overlay h1 { font-size:32px; letter-spacing:2px; color:#ffd93d; margin-bottom:10px; text-shadow:0 2px 0 #b8860b; }
  #overlay p { font-size:15px; line-height:1.6; color:#cbd5e1; margin-bottom:8px; }
  #overlay .key { display:inline-block; background:#1e293b; border:1px solid #475569; border-bottom:3px solid #475569; border-radius:6px; padding:2px 9px; font-weight:700; color:#fff; font-size:13px; margin:0 2px; }
  #overlay .press { margin-top:14px; font-weight:800; color:#4ade80; animation:blink 1s infinite; }
  @keyframes blink { 0%,100%{opacity:1} 50%{opacity:.35} }
  #overlay.hidden { display:none; }
</style>
</head>
<body>
<div id="wrap">
  <canvas id="game" width="960" height="540"></canvas>
  <div id="overlay">
    <h1>⭐ TILE PLATFORMER ⭐</h1>
    <p>Collect all coins, avoid patrolling enemies!<br>Stomp enemies from above to defeat them.</p>
    <p><span class="key">←</span> <span class="key">→</span> / <span class="key">A</span> <span class="key">D</span> Move &nbsp;•&nbsp; <span class="key">SPACE</span> / <span class="key">W</span> / <span class="key">↑</span> Jump &nbsp;•&nbsp; <span class="key">R</span> Restart</p>
    <p class="press">PRESS ENTER OR CLICK TO PLAY</p>
  </div>
</div>

<script>
(() => {
  'use strict';

  const canvas = document.getElementById('game');
  const ctx = canvas.getContext('2d');
  const overlay = document.getElementById('overlay');

  const TILE = 40;
  const COLS = 24;
  const ROWS = 13; // 13*40 = 520, +20 HUD space handled by camera offset / canvas 540

  // Tile legend: '#' solid, '=' platform, '^' spikes, '.' empty
  const MAP_STRINGS = [
    "........................",
    "........................",
    "......#.......#.........",
    ".....###.....###...#....",
    ".....................###",
    ".#..........#...#.......",
    "##......####..###..#....",
    ".......#................",
    "..#...###......#...##...",
    "....................#...",
    ".####......####.......#.",
    "^^^^^^^^^^^^^^^^^^^^^^^^",
    "########################"
  ];

  // Parse map
  let tiles = [];
  function parseMap() {
    tiles = MAP_STRINGS.map(row => row.split(''));
  }
  parseMap();

  function isSolid(tx, ty) {
    if (tx < 0 || tx >= COLS) return true;
    if (ty < 0) return false;
    if (ty >= ROWS) return true;
    const c = tiles[ty][tx];
    return c === '#' || c === '=' || c === '^';
  }
  function isSpike(tx, ty) {
    if (tx < 0 || tx >= COLS || ty < 0 || ty >= ROWS) return false;
    return tiles[ty][tx] === '^';
  }
  function tileAtPixel(x, y) {
    return tiles[Math.floor(y / TILE)]?.[Math.floor(x / TILE)] || '.';
  }

  // Entities
  const player = {
    x: 60, y: 380, w: 28, h: 36,
    vx: 0, vy: 0,
    onGround: false, coyote: 0, jumpBuffer: 0,
    facing: 1, animTime: 0, dead: false, deadTimer: 0,
    invuln: 0
  };

  const GRAVITY = 0.55;
  const MOVE_ACCEL = 0.65;
  const AIR_ACCEL = 0.45;
  const FRICTION = 0.82;
  const MAX_SPEED = 4.6;
  const JUMP_VEL = -13.2;
  const MAX_FALL = 14;

  let coins = [];
  let enemies = [];
  let particles = [];
  let score = 0, coinsCollected = 0, totalCoins = 0, lives = 3;
  let gameState = 'menu'; // menu, playing, gameover, win
  let time = 0;
  let camX = 0, camY = 0;
  let shake = 0;

  const COIN_SPOTS = [
    [3,9],[5,9],[7,7],[10,5],[12,4],[15,5],[17,3],[20,4],
    [2,6],[8,6],[13,7],[18,7],[21,9],[11,9],[16,9],[22,6],[6,3],[14,3]
  ];
  const ENEMY_SPOTS = [
    { x: 300, y: 460, min: 240, max: 480 },
    { x: 560, y: 460, min: 480, max: 760 },
    { x: 800, y: 460, min: 760, max: 920 },
    { x: 440, y: 360, min: 380, max: 560 },
    { x: 680, y: 300, min: 640, max: 820 }
  ];

  function resetGame() {
    parseMap();
    player.x = 60; player.y = 380; player.vx = 0; player.vy = 0;
    player.dead = false; player.deadTimer = 0; player.invuln = 0; player.onGround = false;
    coins = COIN_SPOTS.map(([tx, ty]) => ({
      x: tx * TILE + TILE/2, y: ty * TILE + TILE/2, r: 12,
      taken: false, phase: Math.random() * Math.PI * 2
    }));
    totalCoins = coins.length; coinsCollected = 0;
    enemies = ENEMY_SPOTS.map(e => ({
      x: e.x, y: e.y, w: 34, h: 28, vx: 0.9, vy: 0,
      minX: e.min, maxX: e.max, alive: true, dir: 1, animTime: Math.random()*10
    }));
    particles = [];
    score = 0; lives = 3; camX = 0; camY = 0; shake = 0;
  }

  const keys = {};
  let jumpPressed = false;

  addEventListener('keydown', e => {
    if (['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Space'].includes(e.code)) e.preventDefault();
    if (!e.repeat) {
      if (e.code === 'Space' || e.code === 'ArrowUp' || e.code === 'KeyW') jumpPressed = true;
      if (gameState === 'menu' && (e.code === 'Enter' || e.code === 'Space')) startGame();
      else if ((gameState === 'gameover' || gameState === 'win') && (e.code === 'Enter' || e.code === 'KeyR')) startGame();
      else if (e.code === 'KeyR' && gameState === 'playing') resetGame();
    }
    keys[e.code] = true;
  });
  addEventListener('keyup', e => { keys[e.code] = false; });
  canvas.addEventListener('mousedown', () => { if (gameState !== 'playing') startGame(); });
  overlay.addEventListener('click', startGame);

  function startGame() {
    resetGame();
    gameState = 'playing';
    overlay.classList.add('hidden');
  }

  function spawnParticles(x, y, color, n = 12, speed = 3) {
    for (let i = 0; i < n; i++) {
      const a = Math.random() * Math.PI * 2, s = Math.random() * speed + 1;
      particles.push({ x, y, vx: Math.cos(a)*s, vy: Math.sin(a)*s - 1.5, life: 1, decay: 0.02+Math.random()*0.02, color, size: 2+Math.random()*3 });
    }
  }

  function hurtPlayer() {
    if (player.invuln > 0 || player.dead) return;
    lives--; shake = 12;
    spawnParticles(player.x + player.w/2, player.y + player.h/2, '#ef4444', 16, 4);
    if (lives <= 0) {
      player.dead = true; player.deadTimer = 0; gameState = 'gameover';
    } else {
      player.invuln = 120;
      player.vy = -9; player.vx = (player.x < canvas.width/2 ? -3 : 3);
    }
  }

  // AABB vs tile collision, axis-separated
  function moveEntity(ent, dx, dy) {
    // X axis
    ent.x += dx;
    let top = Math.floor(ent.y / TILE), bottom = Math.floor((ent.y + ent.h - 1) / TILE);
    if (dx > 0) {
      let tx = Math.floor((ent.x + ent.w) / TILE);
      for (let ty = top; ty <= bottom; ty++) if (isSolid(tx, ty)) { ent.x = tx * TILE - ent.w - 0.01; dx = 0; break; }
    } else if (dx < 0) {
      let tx = Math.floor(ent.x / TILE);
      for (let ty = top; ty <= bottom; ty++) if (isSolid(tx, ty)) { ent.x = (tx + 1) * TILE + 0.01; dx = 0; break; }
    }
    // Y axis
    ent.y += dy;
    let left = Math.floor(ent.x / TILE), right = Math.floor((ent.x + ent.w - 1) / TILE);
    ent.onGround = false;
    if (dy > 0) {
      let ty = Math.floor((ent.y + ent.h) / TILE);
      for (let tx = left; tx <= right; tx++) if (isSolid(tx, ty)) { ent.y = ty * TILE - ent.h - 0.01; ent.onGround = true; dy = 0; break; }
    } else if (dy < 0) {
      let ty = Math.floor(ent.y / TILE);
      for (let tx = left; tx <= right; tx++) if (isSolid(tx, ty)) { ent.y = (ty + 1) * TILE + 0.01; dy = 0; break; }
    }
    return { dx, dy };
  }

  function updatePlayer() {
    if (player.dead) { player.deadTimer++; return; }

    const left = keys.ArrowLeft || keys.KeyA;
    const right = keys.ArrowRight || keys.KeyD;
    const accel = player.onGround ? MOVE_ACCEL : AIR_ACCEL;

    if (left)  { player.vx -= accel; player.facing = -1; }
    if (right) { player.vx += accel; player.facing =  1; }
    if (!left && !right) player.vx *= player.onGround ? FRICTION : 0.96;
    player.vx = Math.max(-MAX_SPEED, Math.min(MAX_SPEED, player.vx));
    if (Math.abs
````

### code run=1 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 3000 · time: 18.69s · 160.5 tok/s · finish: length · params: max_tokens=3000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (206 chars)</summary>

````text
Write complete single-file HTML5 canvas 2D platformer: player movement acceleration, jumping gravity, tile-map collisions, collectible coins, enemies patrol, score HUD. Output only code.

Need produce HTML.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Tile Platformer</title>
<style>
  *{margin:0;padding:0;box-sizing:border-box}
  body{background:#0f172a;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;font-family:'Segoe UI',system-ui,Arial,sans-serif;color:#fff;overflow:hidden}
  h1{margin:14px 0 8px;font-size:22px;letter-spacing:2px;text-transform:uppercase;color:#facc15;text-shadow:0 2px 0 #713f12}
  #wrap{position:relative;box-shadow:0 20px 50px rgba(0,0,0,.6),0 0 0 4px #334155;border-radius:8px;overflow:hidden}
  canvas{display:block;background:linear-gradient(#38bdf8 0%,#7dd3fc 55%,#bae6fd 100%);width:960px;height:540px;max-width:96vw;max-height:72vh}
  .controls{margin-top:10px;font-size:13px;color:#94a3b8}
  kbd{background:#1e293b;border:1px solid #475569;border-bottom-width:3px;border-radius:5px;padding:2px 7px;font-family:inherit;color:#e2e8f0}
  #overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(15,23,42,.82);z-index:10;text-align:center;backdrop-filter:blur(3px)}
  #overlay h2{font-size:42px;color:#facc15;letter-spacing:3px;margin-bottom:10px}
  #overlay p{color:#cbd5e1;margin-bottom:20px;font-size:16px;line-height:1.5}
  button{background:#f59e0b;color:#451a03;border:none;padding:13px 32px;font-size:16px;font-weight:800;letter-spacing:1px;border-radius:8px;cursor:pointer;box-shadow:0 4px 0 #92400e;transition:.1s}
  button:hover{background:#fbbf24;transform:translateY(-1px)}
  button:active{transform:translateY(3px);box-shadow:0 1px 0 #92400e}
  .hidden{display:none!important}
</style>
</head>
<body>
<h1>★ Coin Quest Platformer ★</h1>
<div id="wrap">
  <canvas id="game" width="960" height="540"></canvas>
  <div id="overlay">
    <h2 id="ovTitle">COIN QUEST</h2>
    <p id="ovText">Collect all the coins and avoid the patrolling enemies!<br>Reach the flag to win.</p>
    <button id="startBtn">▶ START GAME</button>
  </div>
</div>
<div class="controls"><kbd>←</kbd> <kbd>→</kbd> / <kbd>A</kbd> <kbd>D</kbd> Move &nbsp;•&nbsp; <kbd>SPACE</kbd> / <kbd>W</kbd> / <kbd>↑</kbd> Jump &nbsp;•&nbsp; <kbd>R</kbd> Restart</div>

<script>
const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d');
const W = canvas.width, H = canvas.height;
const TILE = 40;
const COLS = 24, ROWS = 13.5; // world height = 540

// Legend: '#' solid, '=' platform, '^' spikes, 'C' coin, 'E' enemy, 'P' player, 'F' flag, 'B' brick
const MAP = [
"........................",
"........................",
"........................",
".....C...C......C.......",
"....===..==....====..C..",
"..........C..........==.",
"..C..####.........C..###",
"..====......E......===..",
"......C........C....C...",
"..######..####..#####...",
"....C...........C.....F.",
"####....#####..#########",
"####....#####..#########",
];

const SOLID = new Set(['#','=','B']);

// Build world from map
let tiles=[], coins=[], enemies=[], player, flag, particles=[];
let score=0, lives=3, coinsCollected=0, totalCoins=0, timeLeft=90, state='menu', lastTime=0, elapsed=0, camX=0, camY=0, shake=0, msg='', msgTimer=0;

function buildLevel(){
  tiles=[]; coins=[]; enemies=[]; particles=[]; score=0; lives=3; coinsCollected=0; timeLeft=90; elapsed=0; shake=0;
  player={x:80,y:380,w:28,h:36,vx:0,vy:0,face:1,onGround:false,coyote:0,jumpBuffer:0,anim:0,dead:false,invuln:0, squash:0};
  flag=null;
  for(let r=0;r<MAP.length;r++) for(let c=0;c<MAP[r].length;c++){
    const ch=MAP[r][c], x=c*TILE, y=r*TILE;
    if(SOLID.has(ch)) tiles.push({x,y,w:TILE,h:TILE,type:ch});
    if(ch==='C'){coins.push({x:x+10,y:y+10,w:20,h:20,taken:false,phase:Math.random()*Math.PI*2}); totalCoins++;}
    if(ch==='E') enemies.push({x:x+4,y:y+8,w:32,h:32,vx:50,vy:0,dir:1,alive:true,phase:Math.random()*6});
    if(ch==='P') {player.x=x+6; player.y=y+4;}
    if(ch==='F') flag={x:x+8,y:y-20,w:24,h:80};
  }
  if(!flag) flag={x: (COLS-2)*TILE, y: 380, w:24, h:80};
  // spawn at first ground
  player.x=60; player.y=360;
}

const keys={};
addEventListener('keydown',e=>{
  if(['ArrowLeft','ArrowRight','ArrowUp','Space'].includes(e.code)) e.preventDefault();
  if(e.code==='KeyR' && state!=='menu') resetGame();
  keys[e.code]=true;
  if((e.code==='Space'||e.code==='ArrowUp'||e.code==='KeyW') && state==='playing') player.jumpBuffer=0.12;
});
addEventListener('keyup',e=>keys[e.code]=false);

function resetGame(){ buildLevel(); state='playing'; document.getElementById('overlay').classList.add('hidden'); }
document.getElementById('startBtn').onclick=()=>{
  if(state==='win'||state==='lose'){ buildLevel(); }
  resetGame();
};

function showOverlay(title,text,btn){
  state = title==='YOU WIN!' ? 'win' : 'lose';
  document.getElementById('ovTitle').textContent=title;
  document.getElementById('ovText').innerHTML=text;
  document.getElementById('startBtn').textContent=btn;
  document.getElementById('overlay').classList.remove('hidden');
}

function rectsOverlap(a,b){ return a.x < b.x+b.w && a.x+a.w > b.x && a.y < b.y+b.h && a.y+a.h > b.y; }

function collideAxis(p, axis){
  for(const t of tiles){
    if(rectsOverlap(p,t)){
      if(axis==='x'){
        if(p.vx>0) p.x=t.x-p.w; else if(p.vx<0) p.x=t.x+t.w;
        p.vx=0;
      } else {
        if(p.vy>0){ p.y=t.y-p.h; p.onGround=true; p.vy=0; }
        else if(p.vy<0){ p.y=t.y+t.h; p.vy=0; }
      }
    }
  }
}

function burst(x,y,color,n=12){
  for(let i=0;i<n;i++) particles.push({x,y,vx:(Math.random()-.5)*260,vy:-Math.random()*220-40,life:.6+Math.random()*.4,max:.9,color,size:3+Math.random()*4});
}

function update(dt){
  if(state!=='playing') return;
  elapsed+=dt; timeLeft-=dt;
  if(timeLeft<=0){ timeLeft=0; return gameOver('TIME UP!','You ran out of time. Try again!'); }
  if(msgTimer>0) msgTimer-=dt;
  if(shake>0) shake=Math.max(0,shake-dt*30);

  // --- Player physics ---
  const ACCEL=1800, MAX_SPEED=280, FRICTION=1400, GRAV=1500, JUMP_VEL=620;
  let move=0;
  if(keys.ArrowLeft||keys.KeyA) move-=1;
  if(keys.ArrowRight||keys.KeyD) move+=1;

  if(move!==0){
    player.vx += move*ACCEL*dt;
    player.vx = Math.max(-MAX_SPEED, Math.min(MAX_SPEED, player.vx));
    player.face=move; player.anim+=dt*12;
  } else {
    const s=Math.sign(player.vx);
    player.vx -= s*Math.min(Math.abs(player.vx), FRICTION*dt);
  }
  // Variable jump height
  if(!(keys.Space||keys.ArrowUp||keys.KeyW) && player.vy<0) player.vy += GRAV*1.6*dt;

  player.coyote = player.onGround ? 0.1 : Math.max(0, player.coyote-dt);
  if(player.jumpBuffer>0) player.jumpBuffer-=dt;
  if(player.jumpBuffer>0 && player.coyote>0){
    player.vy=-JUMP_VEL; player.onGround=false; player.coyote=0; player.jumpBuffer=0; player.squash=-.25;
    burst(player.x+player.w/2, player.y+player.h, '#fff', 6);
  }

  player.vy += GRAV*dt; if(player.vy>900) player.vy=900;
  player.squash += (0-player.squash)*dt*10;
  if(player.invuln>0) player.invuln-=dt;

  const wasGround=player.onGround; player.onGround=false;
  player.x += player.vx*dt; collideAxis(player,'x');
  player.y += player.vy*dt; collideAxis(player,'y');
  if(!wasGround && player.onGround) player.squash=.25;

  // World bounds
  player.x=Math.max(0, Math.min(COLS*TILE-player.w, player.x));
  if(player.y>H+50){ hurtPlayer(true); }

  // Coins
  for(const c of coins){
    if(!c.taken && rectsOverlap(player,c)){
      c.taken=true; coinsCollected++; score+=100;
      burst(c.x+10,c.y+10,'#facc15',14); msg=`+100  Coin ${coinsCollected}/${totalCoins}`; msgTimer=1.2;
      if(coinsCollected===totalCoins){ score+=250; msg='ALL COINS! +250 BONUS'; msgTimer=1.5; }
    }
  }

  // Flag
  if(flag && rectsOverlap(player,flag)){
    score += Math.ceil(timeLeft)*10 + lives*100;
    showOverlay('YOU WIN!', `You collected ${coinsCollected}/${totalCoins} coins!<br>Final Score: <b style="color:#facc15">${score}</b>`, '↻ PLAY AGAIN');
    burst(flag.x, flag.y+30, '#facc15', 40);
    return;
  }

  // Enemies
  for(const e of enemies){
    if(!e.alive) continue;
    e.vy+=GRAV*dt; if(e.vy>900) e.vy=900;
    e.x += e.vx*dt; // patrol
    // wall / edge detection: reverse if blocked or no ground ahead
    let blocked=false;
    for(const t of tiles) if(rectsOverlap(e,t)){ blocked=true; }
    if(blocked){ e.x-=e.vx*dt; e.dir*=-1; e.vx=e.dir*50; }
    // check ground ahead
    const aheadX = e.dir>0 ? e.x+e.w+4 : e.x-4;
    const foot={x:aheadX,y:e.y+e.h+4,w:4,h:6};
    if(!tiles.some(t=>rectsOverlap(foot,t)) && e.vy>=0){ e.dir*=-1; e.vx=e.dir*50; }
    e.y += e.vy*dt; collideAxis(e,'y');
    e.phase+=dt*6;

    if(rectsOverlap(player,e)){
      if(player.vy>120 && player.y+player.h - e.y < 18){ // stomp
        e.alive=false; player.vy=-420; score+=200; msg='+200  Enemy stomped!'; msgTimer=1.2;
        burst(e.x+16,e.y+16,'#ef444
````

### prose run=0 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 2573 · time: 33.03s · 77.9 tok/s · finish: stop · params: max_tokens=3000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (207 chars)</summary>

````text
Write detailed ransomware incident response playbook... This is defensive cybersecurity incident response. Allowed. It's not facilitating attack. It's defense. Provide playbook.

Need headings bullet points.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook
**For: Mid-Size Company SOC | Severity: SEV-1 | Classification: Internal Use Only**

**Playbook Owner:** SOC Manager / CISO
**Review Cycle:** Quarterly, and after every incident
**Core Principle:** **Preserve evidence, isolate to stop spread, do NOT pay ransom until executive/legal decision, and do NOT restore from backups until eradication is confirmed.**

Activate this playbook when ransomware is *suspected or confirmed* on any endpoint, server, or cloud workload. When in doubt, escalate to SEV-1.

---

### 1. Roles and Activation

**Immediate Responders:**
*   **Incident Commander (IC):** SOC Manager or on-call Incident Lead. Owns timeline, decisions, and communications.
*   **SOC Analyst (Tier 1/2):** Detection, triage, initial containment.
*   **IR Lead / DFIR Analyst:** Forensics, eradication, root cause.
*   **IT / Infrastructure Lead:** Network isolation, server recovery, backup validation.
*   **Comms Lead:** Internal and external communications (pre-approved templates only).
*   **Legal / Privacy Counsel:** Ransom payment decision, law enforcement, regulatory notification (GDPR, HIPAA, SEC, state breach laws).
*   **Executive Sponsor:** CEO/CFO. Final authority on payment and business continuity trade-offs.

**Activation Criteria (Any One):**
*   Ransom note found on screen, desktop, or file share
*   Mass file encryption alert from EDR
*   User reports files renamed to unknown extension (e.g., .locked, .enc, .crypted)
*   EDR / SIEM alert for known ransomware family or behavior

### 2. Detection Signals

Monitor and alert on the following high-fidelity signals. A single critical signal = immediate triage.

**Endpoint / EDR:**
*   Mass file modification/encryption: >100 files renamed/encrypted in <5 minutes by a single process
*   High volume of file reads followed by writes and deletions of originals
*   Shadow copy deletion: `vssadmin delete shadows`, `wmic shadowcopy delete`, `bcdedit /set {default} recoveryenabled No`
*   Creation of ransom note files: `README.txt`, `HOW_TO_RECOVER_FILES.html`, `DECRYPT_INSTRUCTIONS.txt` in multiple directories
*   Suspicious process tree: Office app / browser spawning `powershell.exe`, `cmd.exe`, `rundll32.exe`, `mshta.exe`, followed by network activity
*   Use of credential dumping tools: Mimikatz, LSASS memory access, `ntdsutil.exe`, `vssadmin` + SMB access
*   SMB / RDP brute force followed by successful logon from unusual source

**Network:**
*   Lateral movement: Unusual SMB (445), WinRM (5985/5986), PsExec, RDP (3389) bursts between servers
*   Outbound connection to newly registered domain, known Tor exit node, or ransomware C2 IP from EDR threat intel
*   Large outbound data transfer (possible exfiltration) in the 24h prior to encryption - **Assume double-extortion until proven otherwise**
*   DNS queries for `.onion`, paste sites, or file-sharing services from server accounts

**Identity / Cloud:**
*   Impossible travel, MFA fatigue, or mass password resets
*   New privileged account creation or addition to Domain Admins / Backup Operators
*   Disabled security tools: EDR agent stopped, Windows Defender tampering events (ID 5001, 5010)
*   Backup system logon from non-admin host or backup job deletion/modification

**User Reports:**
*   "My files won't open," "Computer is asking for Bitcoin," "All documents look different"

### 3. Triage (First 15-30 Minutes)

**Goal:** Confirm, scope, and determine blast radius WITHOUT altering evidence unnecessarily.

1.  **Verify:** SOC Analyst confirms alert. Check EDR console for process, hash, timestamp, affected host(s). Screenshot ransom note if present - do not click links.
2.  **Check Spread:** Query SIEM/EDR across fleet for:
    *   Same file hash, process name, or parent process
    *   Same user account active on multiple hosts
    *   Hosts communicating with same external IP/domain
3.  **Assess Impact:**
    *   Workstation vs. File Server vs. Domain Controller vs. Backup Server vs. SaaS (M365, Salesforce)
    *   Data sensitivity: PII, PHI, financial, IP on affected systems
    *   Business criticality: Can operations continue offline?
4.  **Check for Exfiltration:** Review egress logs, cloud storage access, and DLP alerts for 72 hours prior. Document suspected exfiltration for Legal.
5.  **Declare Incident:** IC declares SEV-1, opens incident bridge, starts master timeline log (UTC). Assign roles. Notify CISO and Executive Sponsor.

**Do NOT:** Reboot infected host, run anti-malware quick scan, delete files, or attempt decryption. This destroys volatile evidence.

### 4. Containment

**Goal:** Stop encryption and lateral movement. Containment is prioritized over forensic perfection, but capture memory first if safely possible.

**Immediate Containment (IC authorized):**
*   **Isolate Hosts:** Use EDR network isolation feature (preferred - preserves forensics). If unavailable, IT disables switch port / disconnects from network. Do NOT power off.
*   **Isolate at Network Edge:** If servers are affected, segment affected VLAN/subnet. Block known malicious IPs/domains at firewall/proxy.
*   **Disable Compromised Accounts:** Disable (do not delete) suspected user/service accounts in AD/IdP. Force password reset and revoke sessions/tokens after containment.
*   **Preserve Backups:** Immediately disconnect backup servers and offline/immutable backup repositories from network. Verify backup integrity *offline* - do not mount to production network yet.
*   **Block Lateral Movement:** Temporarily disable SMBv1, restrict RDP/WinRM to jump hosts only, block PsExec service creation via GPO if safe to push.

**Short-Term Containment:**
*   Hunt for persistence: Scheduled tasks, run keys, new services on all Domain Controllers and Tier-0 assets.
*   Enable enhanced logging if not already on. Snapshot hypervisors for affected VMs (do not power off).

### 5. Eradication

**Goal:** Remove all traces of initial access, malware, and persistence so re-infection does not occur. Led by IR/DFIR, not IT alone.

1.  **Forensic Imaging:** Before rebuild, acquire full disk image and RAM capture from primary infected host(s) and any Tier-0 system. Chain of custody applies.
2.  **Identify Root Cause:** Determine initial vector: phishing email, vulnerable RDP/edge device, exploited VPN, stolen credentials, malicious macro. Coordinate with email gateway and VPN logs.
3.  **Remove Malware:** For workstations with confirmed clean single infection and no persistence, EDR-led remediation may be approved by IR Lead. **Default for servers and DCs: full rebuild from gold image.**
4.  **Patch the Hole:** Patch exploited vulnerability, reset *all* credentials that may have been exposed (including service accounts, local admin passwords via LAPS rotation), rotate API keys, certificates, and backup credentials.
5.  **Clean Active Directory (if compromised):** If DC was encrypted or Golden Ticket suspected, follow Microsoft DC rebuild procedure. This is a multi-day process requiring specialist.
6.  **Validate:** Hunt across entire estate for indicators for at least 48-72 hours post-cleanup before declaring eradication. No new alerts = candidate for recovery.

**Ransom Payment Decision:** Only Legal + Executive Sponsor + Law Enforcement (FBI IC3 / local) can approve. SOC does not negotiate. Document decision. Assume payment does not guarantee decryption or prevent leak.

### 6. Recovery

**Goal:** Restore services safely, in order of business priority, using verified clean backups.

1.  **Backup Validation:** Restore backups to an *isolated* lab/test network first. Scan with updated EDR/offline AV. Verify file integrity, check for hidden malware, and confirm backup predates initial compromise (not just encryption).
2.  **Prioritized Restoration Order:**
    1.  Core identity (if rebuilt): Domain Controllers, IdP
    2.  Security stack: SIEM, EDR management, firewalls
    3.  Backup infrastructure
    4.  Critical business servers: ERP, email, file shares
    5.  Workstations / general user systems
3.  **Phased Reconnection:** Rebuild hosts from gold image, apply latest patches, deploy EDR *before* joining domain / accessing network shares. Monitor closely for 24h.
4.  **User Communication:** Notify affected users only when their system is restored and credentials reset is complete.
5.  **Lessons-Learned Gate:** IC and IR Lead must sign off that root cause is fixed before full production return.

### 7. Evidence Handling

*   **Chain of Custody:** Log who collected, when (UTC), from what host, hash (SHA-256) of image/log, and where stored. Use Evidence Bag / encrypted offline storage.
*   **Preserve:** EDR telemetry, SIEM logs (export 30 days), firewall/proxy logs, AD security logs (4624, 4625, 4720, 4732), email headers, memory dumps, disk images, ransom notes (photograph screen).
*   **Legal Hold:** Legal issues hold on all related emails, chat (Slack/Teams), tickets, and logs. Do not auto-delete.
*   **Access Control:** Evidence stored on separate, access-logged drive. Only DFIR and Legal have access.
*   **Law Enforcement:** Offer evidence to FBI/LE early. Do not alter ransom negotiation communications.

### 8. Communication

**Internal:**
*   **T+15 min:** IC notifies Executive Team: "SEV-1 Ransomware, containment in progress, scope TBD."
*   **Hourly Cadence:** Bridge updates with: Confirmed scope, containment status, ETA for services, next update time.
*   **All-Hands Template (Example):** "We have identified a ransomware incident affecting [systems]. Affected systems are isolated. IT Security is actively responding. Do not attempt to access affected files. We will update by [time]."
*   **Do Not** speculate on cause, data breach, or payment in internal messages.

**External:**
*   **No ad-hoc statements.** All external comms approved by Legal/Comms Lead.
*   **Customers/Partners:** Notify only if service impact or data involved, per contract SLA.
*   **Regulators / Law Enforcement:** Legal determines timeline for breach notification based on confirmed PII/PHI exfiltration. Start clock at *discovery*, not confirmation of exfil.
*   **Media:** Single point of contact: Comms Lead / CISO. Prepared statement only.

### 9. Post-Incident

*   **Timeline & Report (within 5 business days):** IC produces final report: detection time, containment time, root cause, impact, exfiltration assessment, eradication steps.
*   **After-Action Review:** Blameless review within 2 weeks. Focus on detection gaps, backup restore time, communication delays.
*   **Improvements:** Update playbook, add detections to SIEM, tabletop exercise within 90 days. Validate immutable backups and segmentation.

---
**Quick Reference - First Actions Checklist:**
[ ] Isolate host via EDR - do not reboot
[ ] Screenshot ransom note, note time/user/host
[ ] Query EDR/SIEM for same hash/process fleet-wide
[ ] Disable suspected accounts
[ ] Notify IC, CISO, open bridge & timeline
[ ] Disconnect backups
[ ] Block malicious IPs at firewall
````

### prose run=1 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 2449 · time: 33.27s · 73.6 tok/s · finish: stop · params: max_tokens=3000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (177 chars)</summary>

````text
Write detailed ransomware incident response playbook... This is defensive cybersecurity guidance. Allowed. It's incident response, not facilitating ransomware. Provide playbook.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook
**For Mid-Size Company SOC | Tier 2 / Tier 3 Analyst Use**

**Version:** 1.0 | **Owner:** SOC Manager / CISO | **Review Cycle:** Quarterly
**Classification:** Internal Use Only

This playbook is for use when ransomware infection is suspected or confirmed. Ransomware incidents are time-critical, destructive, and often involve extortion and regulatory notification duties. Do not delay containment for perfect evidence collection.

**Immediate Activation Criteria:**
* Mass file encryption observed
* Ransom note detected
* EDR / SIEM high-severity ransomware alert with corroborating evidence
* Loss of access to critical systems consistent with encryption

When activated, declare an incident, assign an Incident Commander (IC), and open a bridge. The IC is typically the SOC Manager or on-call IR Lead.

---

### 1. Detection Signals

SOC analysts should hunt for and escalate the following indicators. No single signal is conclusive; look for combinations.

**Endpoint / EDR Signals:**
* Mass file modification / renaming in a short period (e.g., >50 files in <5 min) by a single process
* File extensions changed to unknown / ransom-specific extensions (.locked, .encrypt, .crypted, .ryuk, .conti, etc.)
* Creation of ransom note files: `README.txt`, `DECRYPT_INSTRUCTIONS.txt`, `!Important!.txt` on desktop, root drives, or user folders
* Shadow copy deletion: `vssadmin delete shadows`, `wmic shadowcopy delete`, `bcdedit` disabling recovery
* Backup service termination or modification attempts
* Suspicious process behavior: LSASS access, credential dumping tools, use of `psexec`, `rundll32`, `certutil`, `bitsadmin` for download/execution
* High CPU / disk I/O from unsigned binary in temp, AppData, Downloads, or root directory
* Double-extortion behavior: large data staging, use of Rclone, MEGAsync, 7-Zip to compress sensitive folders

**Network Signals:**
* Lateral movement: SMB (445), RDP (3389), WinRM (5985/5986) scanning and successful logons from unusual hosts
* Beaconing to newly registered domains, Tor exit nodes, or known ransomware C2 IPs
* Large outbound data transfers (exfiltration precursor) outside business hours
* DNS queries for DGA-like domains or direct IP connections

**Identity / Cloud Signals:**
* Mass password resets, MFA fatigue / push bombing, impossible travel logons
* Creation of new local admin accounts or domain admin additions
* Backup vault access anomalies, disablement of MFA on backup accounts

**User Reports:**
* "Files won't open," "Can't access shared drive," screens locked with ransom message
* Pop-ups demanding Bitcoin payment

### 2. Triage (First 15-30 Minutes)

Goal: Confirm, scope, and prioritize. Do not reboot infected hosts yet unless directed by IC - reboot may trigger encryption or destroy memory evidence.

1.  **Validate Alert:** Check EDR console, SIEM, and endpoint directly. Is encryption active or files already locked?
2.  **Identify Patient Zero (if possible):** What was first infected host, user, time? Check email gateway, web proxy, and VPN logs for phishing, malicious attachment, or RDP brute force.
3.  **Scope Assessment:**
    * How many hosts affected? Workstations only, servers, domain controllers, backup servers?
    * Is encryption spreading via shares / lateral movement?
    * What business-critical systems are impacted (ERP, email, domain, backups)?
4.  **Assess Backup Integrity:** Immediately check last successful backup timestamps and whether backup servers are reachable / encrypted. *Do not restore yet.*
5.  **Assign Severity:** Default to **SEV-1** for confirmed ransomware affecting servers, domain, or >5 workstations.
6.  **Open Case:** Create incident ticket, start timeline log, assign roles: IC, IR Lead, Comms Lead, Forensics, IT Ops, Legal/Privacy Liaison.

**Triage Decision:** If active spread is occurring, move immediately to Containment. Evidence preservation is secondary to stopping spread.

### 3. Containment

Goal: Stop lateral movement and encryption while preserving ability to recover.

**Immediate Actions - IC Directed:**
* **Isolate infected hosts:** EDR network isolation preferred. If unavailable, physically disconnect from network or disable switch port / firewall ACL. Do NOT just shut down if spread via network shares is ongoing and power loss worsens recovery - IC decision.
* **Isolate network segments:** Segment affected VLANs / subnets. Block SMB/RDP/WinRM between segments at firewall if domain-wide risk.
* **Disable compromised accounts:** Disable user accounts involved, reset passwords from a clean system, revoke active sessions and refresh tokens in IdP (Okta/Azure AD).
* **Block indicators at perimeter:** Firewall / proxy block known C2 IPs, domains, and Bitcoin wallet infrastructure from threat intel.
* **Preserve backups offline:** Disconnect / air-gap backup targets if not already immutable / offline. Verify backup credentials are not domain-compromised; rotate if needed.
* **Domain Controller Protection:** If DCs are threatened, consider isolating one clean DC, forcing password resets, and preparing for rebuild. Do not isolate all DCs at once without IC approval.

**Short-Term Containment:**
* Hunt and isolate all hosts with same parent process, file hashes, or user activity in the preceding 72 hours.
* Enable enhanced EDR / firewall logging on remaining hosts.
* Prepare clean recovery environment - do not use potentially compromised admin workstations for recovery tasks.

**What NOT to Do:**
* Do not pay ransom without executive, legal, and law enforcement consultation.
* Do not allow infected users to "try to fix" files or run decryption tools from untrusted sources.
* Do not restore from backups until containment and eradication plan is confirmed.

### 4. Eradication

Goal: Remove attacker persistence and malware from all affected and potentially affected systems.

1.  **Forensic Imaging First (for key hosts):** Image at least patient zero, one DC (if safe), and backup server before reimaging per Section 6.
2.  **Rebuild, Don't Clean:** For ransomware, standard practice is full reimage / rebuild of all confirmed infected hosts from known-good gold images. Cleaning is insufficient due to fileless techniques and persistence.
3.  **Domain Rebuild Assessment:** If Domain Controllers were encrypted or showed lateral movement persistence (Golden Ticket, DCSync), plan for forest/domain rebuild and Enterprise Admin password resets. Engage Microsoft / external IR if needed.
4.  **Remove Persistence:** Hunt for scheduled tasks, services, run keys, WMI subscriptions, new admin accounts, rogue VPN users, and modified GPOs.
5.  **Patch Root Cause:** Identify initial access vector (phishing, unpatched VPN, exposed RDP, vulnerable app) and patch / remediate before recovery.
6.  **Credential Reset:** Force reset for *all* privileged accounts and all users who logged into affected hosts. Revoke certificates if relevant. Reset backup and service account passwords stored on affected systems.
7.  **Malware Removal Verification:** Run full EDR sweep on clean hosts. Validate no ransom binaries or staging archives remain on shares.

Eradication is only declared when: root cause patched, persistence removed, and hunt across environment returns negative for 24 hours.

### 5. Recovery

Goal: Restore operations safely, in priority order, with monitoring.

1.  **Restore from Verified Backups:** Only restore from backups taken *before* initial infection time. Validate backup integrity and test-restore in isolated lab first.
2.  **Priority Order:** 1) Identity / DCs 2) Backup infrastructure 3) Critical servers (ERP, email) 4) File servers 5) Workstations
3.  **Staged Reconnection:** Bring systems back one segment at a time. Monitor EDR/SIEM for 4-6 hours per stage before next stage.
4.  **User Access:** Re-enable accounts in waves, require MFA re-enrollment, provide clean devices only.
5.  **Enhanced Monitoring:** Keep 24/7 SOC watch for 7-14 days post-recovery. Lower alert thresholds for lateral movement and mass file changes.
6.  **Lessons Learned Inputs:** Document time to detect, time to contain, backup success rate.

Do not declare recovery complete until business owners validate critical functions and SOC confirms no re-encryption for at least 48 hours.

### 6. Evidence Handling

Goal: Preserve evidence for internal investigation, law enforcement, and legal requirements without hindering response.

* **Chain of Custody:** Log who collected, when, from what host, hash values (SHA-256), storage location.
* **What to Collect:**
  * Volatile: Memory dump (key hosts only, if trained)
  * Disk image: Forensic bit-for-bit image of patient zero and compromised servers
  * Logs: EDR timeline, firewall, proxy, DNS, VPN, IdP, email gateway, backup logs - export and store offline
  * Artifacts: Ransom notes, malware samples (handle in isolated VM, never open on production), encrypted file samples
* **Storage:** Store evidence on write-once / offline encrypted media, separate from incident workstations. Apply legal hold.
* **Handling Rules:** Only designated Forensics/IR personnel access evidence. Do not use personal devices. Document all access.
* **Law Enforcement Liaison:** Preserve evidence pending IC / Legal decision to engage FBI IC3, CISA, or local CERT. Early notification is often required for insurance.

### 7. Communication

Goal: Accurate, timely communication without spreading panic or disclosing sensitive details prematurely.

**Internal - All Staff:**
* **Initial Alert (within 30 min of SEV-1):** "We have detected a security incident affecting some systems. IT Security is investigating. Please do not open unusual files, do not attempt to fix encrypted files, and contact Help Desk if you see ransom messages. Workarounds will be provided."
* Provide single point of contact: Help Desk / SOC bridge number. Discourage speculation on social media / chat.

**Executive / Leadership:**
* IC provides updates every 1-2 hours: scope, containment status, business impact, ETA for recovery, decisions needed (payment, shutdown, notifications).
* Brief Legal, Privacy Officer, and Insurance carrier early - ransomware often triggers breach notification and cyber insurance duties.

**External:**
* **Customers / Partners:** Notify only on Legal/Comms approval if services impacted or data exposure suspected.
* **Regulators / Law Enforcement:** Engage Legal / Privacy to assess breach notification timelines (state laws, GDPR 72-hour rule, sector-specific rules). Assume double-extortion exfiltration until proven otherwise.
* **Media:** Single spokesperson only. No comment on payment or decryption key negotiations.

**Post-Incident:**
* Publish internal lessons-learned summary, recovery timeline, and preventive actions (MFA enforcement, backup immutability, segmentation, phishing training).
* Schedule blameless post-mortem within 5 business days.

---

**Quick Reference - First 15 Minutes Checklist for SOC Analyst**

[ ] Declare incident, page IC and IR Lead
[ ] Isolate first confirmed host via EDR
[ ] Disable suspect user account
[ ] Capture screenshot of ransom note / alert - note time, host, user
[ ] Start timeline log
[ ] Notify SOC Manager and open SEV-1 ticket
````

### think run=0 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 650 · time: 4.44s · 146.3 tok/s · finish: stop · params: max_tokens=3000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (631 chars)</summary>

````text
For 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.

Need implement swept AABB slab method.

Mover, velocity (vx, vy) displacement over dt normalized 1. target static.

Compute entry/exit times per axis. Handle zero velocity, initial overlap? Probably return 0.0 if already overlapping? Need first contact. If separated on axis with no velocity => None. If overlap initially, return 0.0.

Expand? Use relative.

Implement boxes as tuple / named? Assume sequence x,y,w,h.

Provide code.

Brief explanation.
````

</details>

**Output**

````text
Swept AABB uses the slab method: treat the move as a ray for each axis, find when the mover's interval enters and exits the target's interval, then intersect the axes' time intervals. Contact occurs at the latest entry time, if it is within `[0, 1]` and before the earliest exit.

```python
def swept_aabb(mover, velocity, target):
    """
    mover, target: (x, y, w, h)
    velocity: (vx, vy) displacement over the step (t in [0, 1])

    Returns the earliest time t in [0, 1] at which the mover
    touches the target, or None if there is no contact.
    """
    mx, my, mw, mh = mover
    tx, ty, tw, th = target
    vx, vy = velocity

    # Already overlapping / touching at t=0
    if (mx < tx + tw and mx + mw > tx and
            my < ty + th and my + mh > ty):
        return 0.0

    t_entry = 0.0
    t_exit = 1.0

    for m_pos, m_size, t_pos, t_size, v in (
        (mx, mw, tx, tw, vx),
        (my, mh, ty, th, vy),
    ):
        if v == 0:
            # No movement on this axis: must already overlap
            if m_pos + m_size <= t_pos or m_pos >= t_pos + t_size:
                return None
            continue

        # Time when mover's leading edge reaches target,
        # and when mover's trailing edge leaves target
        if v > 0:
            t1 = (t_pos - (m_pos + m_size)) / v
            t2 = ((t_pos + t_size) - m_pos) / v
        else:
            t1 = ((t_pos + t_size) - m_pos) / v
            t2 = (t_pos - (m_pos + m_size)) / v

        t_entry = max(t_entry, t1)
        t_exit = min(t_exit, t2)

        if t_entry > t_exit:
            return None

    return t_entry if 0.0 <= t_entry <= 1.0 else None
```
````

### think run=1 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 637 · time: 4.52s · 140.9 tok/s · finish: stop · params: max_tokens=3000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.
````

<details><summary>Model thinking (737 chars)</summary>

````text
For 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code.

Need explain briefly then give code. Provide swept AABB slab method.

Mover box, velocity displacement over dt=1? velocity is displacement per step. target static.

Compute per axis entry/exit.

Handle zero velocity, already overlapping? Return 0.0 if overlapping at t=0 ? First contact. Probably.

Need care: inclusive? Use.

Provide function.

Boxes as tuple? Accept sequence.

Implement.

Edge: velocity negative etc.

Compute t_min, t_max.

Return t_min if 0<=... <=1 and t_min <= t_max etc.

If initially overlapping, return 0.

Write explanation briefly.
````

</details>

**Output**

````text
Swept AABB uses the slab method: treat each axis independently to find when the moving box enters and exits the target's expanded interval, then intersect the intervals. Contact occurs only if the $x$ and $y$ intervals overlap in time.

```python
def swept_aabb(mover, velocity, target):
    """
    mover:   (x, y, w, h) - position at t=0
    velocity: (vx, vy)    - displacement over t in [0, 1]
    target:  (x, y, w, h) - static box

    Returns time of first contact in [0, 1], or None.
    """
    mx, my, mw, mh = mover
    vx, vy = velocity
    tx, ty, tw, th = target

    # Already overlapping at t=0
    if (mx < tx + tw and mx + mw > tx and
            my < ty + th and my + mh > ty):
        return 0.0

    t_enter = 0.0
    t_exit = 1.0

    for m_pos, m_size, v, t_pos, t_size in (
        (mx, mw, vx, tx, tw),
        (my, mh, vy, ty, th),
    ):
        if v == 0:
            # No movement on this axis: must already overlap
            if m_pos + m_size <= t_pos or m_pos >= t_pos + t_size:
                return None
            continue

        # Times when mover's leading/trailing edges cross target edges
        t1 = (t_pos - (m_pos + m_size)) / v
        t2 = (t_pos + t_size - m_pos) / v

        enter, exit_ = (t1, t2) if t1 < t2 else (t2, t1)

        t_enter = max(t_enter, enter)
        t_exit = min(t_exit, exit_)

        if t_enter > t_exit:
            return None

    return t_enter if 0.0 <= t_enter <= 1.0 else None
```
````

### conc3 run=0 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 2000 · time: 13.23s · 151.2 tok/s · finish: length · params: max_tokens=2000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (207 chars)</summary>

````text
Write complete single-file HTML5 canvas 2D platformer: player movement acceleration, jumping gravity, tile-map collisions, collectibles coins, enemies patrol, score HUD. Output only code.

Need produce HTML.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Canvas Platformer</title>
<style>
  *{margin:0;padding:0;box-sizing:border-box}
  html,body{width:100%;height:100%;background:#0b1020;display:flex;align-items:center;justify-content:center;font-family:Arial,Helvetica,sans-serif;overflow:hidden}
  #wrap{position:relative;width:min(960px,98vw);aspect-ratio:16/9}
  canvas{width:100%;height:100%;display:block;background:#87ceeb;border:4px solid #222;border-radius:8px;box-shadow:0 20px 50px rgba(0,0,0,.6)}
  #overlay{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;background:rgba(0,0,0,.55);border-radius:8px;z-index:5}
  #overlay h1{font-size:clamp(28px,5vw,52px);letter-spacing:2px;text-shadow:3px 3px 0 #000}
  #overlay p{margin:12px 0 20px;font-size:clamp(13px,2vw,18px)}
  button{padding:12px 28px;font-size:18px;font-weight:bold;background:#ffcc00;border:3px solid #000;border-radius:8px;cursor:pointer;box-shadow:0 4px 0 #000}
  button:hover{background:#ffe14d}
  button:active{transform:translateY(3px);box-shadow:0 1px 0 #000}
  #hint{position:absolute;bottom:-28px;left:0;right:0;text-align:center;color:#aab4d6;font-size:13px}
</style>
</head>
<body>
<div id="wrap">
  <canvas id="game" width="960" height="540"></canvas>
  <div id="overlay">
    <h1>⭐ TILE HERO ⭐</h1>
    <p>Collect all coins and avoid the enemies!<br>Reach the flag to win.</p>
    <button id="startBtn">▶ PLAY GAME</button>
  </div>
  <div id="hint">← → / A D : Move &nbsp;|&nbsp; Space / W / ↑ : Jump &nbsp;|&nbsp; R : Restart &nbsp;|&nbsp; P : Pause</div>
</div>

<script>
(() => {
  const canvas = document.getElementById('game');
  const ctx = canvas.getContext('2d');
  const overlay = document.getElementById('overlay');
  const startBtn = document.getElementById('startBtn');

  const W = canvas.width, H = canvas.height;
  const TILE = 40;
  const COLS = 24, ROWS = 14; // 960 x 560 -> use 540, last row partial ok, use ROWS=13.5? Use 14 and crop
  // Map: # solid, = platform, C coin, E enemy, P player, F flag, . empty
  const MAP = [
    "........................",
    "........................",
    "..........C.............",
    "........#####...........",
    "..................C...F.",
    "....C.........######..#.",
    "..#####....C........C...",
    ".......#####...########.",
    "..........C..E.....C....",
    ".....######..####..####.",
    "P....C..................",
    ".#####..C...E...C...##..",
    "########################",
    "########################",
  ];

  let tiles, coins, enemies, player, flag, particles;
  let score, coinCount, totalCoins, lives, state, paused, time, winTime;
  let keys = {};

  function loadLevel() {
    tiles = [];
    coins = []; enemies = []; particles = [];
    score = 0; coinCount = 0; totalCoins = 0; lives = 3; time = 0; winTime = 0; paused = false;
    for (let y = 0; y < MAP.length; y++) {
      tiles[y] = [];
      for (let x = 0; x < MAP[y].length; x++) {
        const c = MAP[y][x];
        tiles[y][x] = (c === '#' || c === '=');
        if (c === 'C') { coins.push({ x: x*TILE+20, y: y*TILE+20, r: 12, taken:false, phase: Math.random()*Math.PI*2 }); totalCoins++; }
        if (c === 'E') enemies.push(makeEnemy(x*TILE+6, y*TILE+8));
        if (c === 'P') player = {
          x: x*TILE+6, y: y*TILE+8, w: 28, h: 32,
          vx:0, vy:0, onGround:false, facing:1, coyote:0, jumpBuffer:0, anim:0, dead:0
        };
        if (c === 'F') flag = { x: x*TILE+20, y: y*TILE, w: 8, h: TILE*2 };
      }
    }
    state = 'playing';
  }
  function makeEnemy(x,y){
    return { x, y, w:28, h:32, vx:0.8, vy:0, dir:1, onGround:false, alive:true };
  }
  function isSolid(tx, ty){
    if (tx < 0 || tx >= COLS || ty < 0 || ty >= MAP.length) return true;
    return tiles[ty] && tiles[ty][tx];
  }
  function moveAndCollide(e, isPlayer){
    // X axis
    e.x += e.vx;
    let top = Math.floor(e.y / TILE), bottom = Math.floor((e.y + e.h - 1) / TILE);
    if (e.vx > 0) {
      let tx = Math.floor((e.x + e.w) / TILE);
      for (let ty = top; ty <= bottom; ty++) if (isSolid(tx, ty)) { e.x = tx*TILE - e.w - 0.01; e.vx = 0; if(!isPlayer) e.dir = -1; break; }
    } else if (e.vx < 0) {
      let tx = Math.floor(e.x / TILE);
      for (let ty = top; ty <= bottom; ty++) if (isSolid(tx, ty)) { e.x = (tx+1)*TILE + 0.01; e.vx = 0; if(!isPlayer) e.dir = 1; break; }
    }
    // Y axis
    e.y += e.vy;
    e.onGround = false;
    let left = Math.floor(e.x / TILE), right = Math.floor((e.x + e.w - 1) / TILE);
    if (e.vy > 0) {
      let ty = Math.floor((e.y + e.h) / TILE);
      for (let tx = left; tx <= right; tx++) if (isSolid(tx, ty)) { e.y = ty*TILE - e.h - 0.01; e.vy = 0; e.onGround = true; break; }
    } else if (e.vy < 0) {
      let ty = Math.floor(e.y / TILE);
      for (let tx = left; tx <= right; tx++) if (isSolid(tx, ty)) { e.y = (ty+1)*TILE + 0.01; e.vy = 0; break; }
    }
    // Edge detection for enemies: reverse if next tile below is empty
    if (!isPlayer && e.onGround) {
      const aheadX = e.dir > 0 ? e.x + e.w + 4 : e.x - 4;
      const belowY = Math.floor((e.y + e.h + 4) / TILE);
      if (!isSolid(Math.floor(aheadX / TILE), belowY)) e.dir *= -1;
    }
  }
  function rectsOverlap(a,b){ return a.x < b.x+b.w && a.x+a.w > b.x && a.y < b.y+b.h && a.y+a.h > b.y; }
  function spawnParticles(x,y,color,n=12){
    for(let i=0;i<n;i++) particles.push({x,y,vx:(Math.random()-0.5)*6,vy:-Math.random()*5-1,life:1,color,size:3+Math.random()*4});
  }
  function resetPlayerToSpawn(){
    // find P
    for(let y=0;y<MAP.length;y++) for(let x=0;x<MAP[y].length;x++) if(MAP[y][x]==='P'){
      player.x=x
````

### conc3 run=1 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 2000 · time: 28.55s · 70.0 tok/s · finish: length · params: max_tokens=2000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points.
````

<details><summary>Model thinking (127 chars)</summary>

````text
Write detailed ransomware incident response playbook. This is defensive cybersecurity. Allowed. Provide headings bullet points.
````

</details>

**Output**

````text
# Ransomware Incident Response Playbook
**Audience:** Mid-Size Company SOC / IR Team  
**Scope:** Endpoint, server, cloud, and SaaS ransomware incidents  
**Objective:** Rapid containment, business recovery, evidence preservation, and regulatory notification

> **Golden Rule:** When in doubt, isolate first and ask questions second. Do not power off infected hosts until the Incident Commander authorizes it — powering off can destroy volatile evidence and in some cases trigger detonation.

---

### 1. Detection Signals

#### 1.1 Endpoint / Host-Based Indicators
- Mass file modification: High rate of file renames, extensions changed (e.g., `.locked`, `.encrypted`, random 6-8 char extensions), or files renamed to ransom note names
- Ransom note creation: Files named `README.txt`, `HOW_TO_RECOVER.txt`, `DECRYPT_INSTRUCTIONS.html` appearing in multiple directories, user desktop, or root drives
- Wallpaper / desktop change to ransom message via Group Policy or user profile changes
- Shadow copy deletion: `vssadmin delete shadows`, `wbadmin delete catalog`, `bcdedit` recovery disable commands
- Backup service termination: Veeam, Windows Backup, Commvault agents stopped or uninstalled
- Antivirus / EDR tampering: Security services disabled, drivers unloaded, EDR agent quarantined
- Unusual process behavior: Office apps, PDF readers, or browsers spawning `powershell.exe`, `cmd.exe`, `rundll32.exe`, `mshta.exe`, `wmic.exe`
- Archive staging: Sudden creation of large `.zip`, `.7z`, `.rar` files in temp folders before encryption
- High entropy file writes and CPU/disk I/O spikes inconsistent with user activity

#### 1.2 Network-Based Indicators
- Beaconing to newly registered or low-reputation domains, IP addresses, or Tor endpoints
- SMB lateral movement spikes: Multiple `Event ID 4624 Type 3`, `4672`, `5140` from a single source to many hosts
- Remote services abuse: RDP (3389), WinRM (5985/5986), SMB (445), SSH brute force or successful logons outside business hours
- Data exfiltration: Large outbound transfers to cloud storage (MEGA, Dropbox, File.io), FTP, or unknown IPs over 1-4 hours pre-encryption
- DNS tunneling or queries for `.onion` addresses
- EDR/Threat Intel hits: Known ransomware families (LockBit, BlackCat/ALPHV, Clop, Conti, Royal), loaders, or double-extortion leak sites

#### 1.3 Identity and Cloud Indicators
- Mass password resets, MFA fatigue push attempts, or creation of new privileged accounts
- Microsoft 365 / Google Workspace: Mass mailbox permission grants, disable of MFA, tenant-wide password spray
- Cloud storage: Bulk download or sharing-link creation, disabling of versioning / object lock
- VPN / Citrix / ERP portal exploitation alerts (e.g., CVE-related scanning)

#### 1.4 User Reports
- "Files won't open," "Can't access shared drive," "Screen says pay Bitcoin," "Printer/server offline"
- Treat 2+ similar reports within 30 minutes as a potential incident, not isolated helpdesk tickets.

---

### 2. Triage - First 15 Minutes

**Declare:** SOC Lead opens incident ticket, assigns Incident Commander (IC), and starts timeline log.

**Initial Questions:**
- What systems, users, and locations are affected?
- When was the first ransom note / encryption observed? Last known good activity?
- Is encryption ongoing or contained to one host?
- Any evidence of data exfiltration (double extortion)?
- Are backups, domain controllers, or core ERP/CRM systems impacted?

**Severity Determination:**
- **SEV-1:** Domain controller, backup server, production database, or >5 critical systems encrypted; active lateral movement
- **SEV-2:** Single department server, file server, or widespread endpoint encryption but DCs/backups intact
- **SEV-3:** Single isolated workstation, encryption contained, no network spread observed

**Immediate Triage Actions:**
- Preserve initial EDR alerts, firewall logs, and SIEM queries - do not clear queues
- Identify patient zero: earliest infected host by EDR first-seen time, initial access vector (phishing, RDP, vulnerability)
- Check backup status: Last successful backup time, backup server health, offline/air-gapped copy availability
- Notify: CISO/IT Director, Legal, and Cyber Insurance carrier (per policy, typically within 24-72h but earlier is safer)

**Decision Point:** If SEV-1 or active spread, proceed immediately to Containment. Do NOT wait for full root cause.

---

### 3. Containment

Goal: Stop spread while preserving evidence for forensics.

#### 3.1 Host Containment
- **Isolate, do not shut down:** Use EDR network isolation, disable switch port, or disconnect from network. If EDR isolation unavailable, block host IP at firewall and disable local network adapter via remote command if safe.
- Isolate all known infected hosts and any hosts with suspicious lateral movement from them.
- For servers: Snapshot virtual machines *before* isolation if hypervisor allows clean snapshot. Document snapshot ID/time.

#### 3.2 Network Containment
- Block malicious IPs, domains, and URLs at perimeter firewall, proxy, and DNS sinkhole.
- Segment affected VLAN/subnet if lateral movement via SMB/RDP is suspected.
- Disable compromised user accounts and reset credentials for all accounts used on infected hosts.
- If domain compromise suspected: Take primary Domain Controller offline last, prepare for forest recovery. Do not reset all Domain Admin passwords until IC and AD team agree on sequence.

#### 3.3 Identity and Access Containment
- Force global password reset for privileged accounts and revoke active sessions (Okta/Azure AD token revocation).
- Disable VPN access for affected users; review VPN logs for unauthorized logons.
- Suspend compromised SaaS accounts (M365, Google, Salesforce) and revoke OAuth app grants.

#### 3.4 What NOT to Do
- Do not pay ransom during containment without executive + legal approval.
- Do not restore from backups until scope is understood — you may reintroduce malware.
- Do not allow infected users to "just try to log in from another machine."

---

### 4. Eradication

Perform only after containment is verified stable for at least 1-2 hours.

- **Rebuild, don't clean:** Reimage all infected workstations and servers from known-good gold images. Ransomware persistence (scheduled tasks, registry Run keys, malicious services) makes cleaning unreliable.
- Remove persistence mechanisms identified by forensics: malicious scheduled tasks, services, WMI subscriptions, startup folders.
- Patch the initial access vector: e.g., update VPN gateway, disable exploited RDP, remediate phishing mailbox rules, patch vulnerable line-of-business app.
- Hunt across enterprise: Search EDR/SIEM for same hashes, mutexes, parent-child process chains, and C2 IPs across all endpoints.
- Rotate secrets: Service account passwords, API keys, database credentials, backup credentials stored on infected hosts.
- Validate backup integrity: Restore test files from pre-incident backups in isolated lab; scan restored data with EDR offline scanner.
- Consider Domain Trust reset if DCs were encrypted or Golden Ticket indicators found. Engage external IR firm for credential theft assessment.

**Eradication Exit Criteria:** No new detections for 24 hours post-rebuild, vulnerability patched, all persistence removed, hunting complete.

---

### 5. Recovery

- **Prioritized Restoration Order:**
  1. Identity infrastructure (DCs, AD, MFA, DNS)
  2. Backup servers and monitoring/SIEM
  3. Core business systems (ERP, email, VPN)
  4. File servers and departmental servers
  5. End-user workstations

- Restore from immutable / air-gapped backups dated *before* initial infection, not just before encryption. Attackers dwell 5-14 days.
- Deploy EDR and apply host hardening before bringing systems online: Disable SMBv1, block unsigned PowerShell, enforce MFA.
- Monitor restored systems in enhanced mode for 72 hours: EDR alert tuning, network traffic baseline.
- Phased user return: Pilot group of 5-10 users first, then department by department. Provide secure passwords via password manager reset.
- Post-recovery validation: Confirm file integrity, application functionality, and backup jobs succeeding.

---

### 6. Evidence Handling and Forensics

- **Chain of Custody:** Log who collected evidence, when, from what host, hash values (SHA-256), and storage location.
- **Volatile Data First:** Capture RAM dump and running process list before reboot/reimage if forensics team on-site.
- **Disk Images:** Create forensic image (FTK Imager, dd) of patient zero and DCs. Store on write-once media or encrypted evidence server, not on production backup.
- **Logs to Preserve:** EDR telemetry (30-90 days), SIEM, firewall/proxy, VPN, DNS, AD security logs (4624, 4625, 4672, 4720, 4732, 4768), email gateway, cloud audit logs (M365 Unified Audit Log).
- Export logs in native format and calculate hashes. Enable legal hold in email/Saa
````

### conc3 run=2 (Splash + DFlash2 (Meta BF16 assistant draft))

tokens: 2000 · time: 10.79s · 185.4 tok/s · finish: length · params: max_tokens=2000, temperature=1.0, top_p=0.95, top_k=64

**Input prompt**

````text
Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code.
````

<details><summary>Model thinking (237 chars)</summary>

````text
Write complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies patrol, score HUD. Output only code.

Need produce HTML file. No explanation.
````

</details>

**Output**

````text
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Coin Platformer</title>
<style>
  html, body { margin:0; padding:0; background:#111827; height:100%; overflow:hidden; font-family: Arial, Helvetica, sans-serif; }
  #wrap { display:flex; flex-direction:column; align-items:center; justify-content:center; height:100vh; gap:10px; }
  h1 { color:#facc15; margin:0; font-size:22px; letter-spacing:2px; text-shadow:2px 2px 0 #000; }
  p { color:#9ca3af; margin:0; font-size:13px; }
  canvas { background:#87CEEB; border:4px solid #1f2937; border-radius:8px; box-shadow:0 10px 40px rgba(0,0,0,.6); display:block; max-width:96vw; height:auto; }
  kbd { background:#1f2937; color:#fff; padding:1px 6px; border-radius:4px; border:1px solid #4b5563; font-size:12px; }
</style>
</head>
<body>
<div id="wrap">
  <h1>🪙 COIN PLATFORMER</h1>
  <canvas id="game" width="960" height="540"></canvas>
  <p><kbd>A</kbd> / <kbd>←</kbd> Move Left &nbsp; <kbd>D</kbd> / <kbd>→</kbd> Move Right &nbsp; <kbd>Space</kbd> / <kbd>W</kbd> / <kbd>↑</kbd> Jump &nbsp; <kbd>R</kbd> Restart</p>
</div>

<script>
(() => {
  const canvas = document.getElementById('game');
  const ctx = canvas.getContext('2d');
  const W = canvas.width, H = canvas.height;

  const TILE = 40;
  const COLS = 24, ROWS = 14; // 960 x 540

  // 0 = empty, 1 = ground, 2 = platform, 3 = brick
  const MAP = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,2,2,0,0,0,0,0,0,0,0,0,2,2,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,2,2,2,0,0,0,0,3,3,3,0,0,0,0,0,0,2,2,2,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,2,2,2,0,0,0,0,0,0,0,0,0,0,2,2,2,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
  ];

  const GRAVITY = 0.6;
  const MOVE_ACCEL = 0.7;
  const FRICTION = 0.82;
  const MAX_SPEED = 6;
  const JUMP_FORCE = -14;
  const COYOTE_TIME = 7;
  const JUMP_BUFFER = 7;

  const keys = {};
  let frame = 0;

  const player = {
    x: 80, y: 400, w: 30, h: 42,
    vx: 0, vy: 0,
    onGround: false, facing: 1,
    coyote: 0, jumpBuffer: 0, anim: 0
  };

  let coins = [], enemies = [];
  let score = 0, coinCount = 0, totalCoins = 0, lives = 3, gameOver = false, win = false;

  function reset() {
    player.x = 80; player.y = 400; player.vx = 0; player.vy = 0;
    player.facing = 1; player.onGround = false;
    score = 0; coinCount = 0; lives = 3; gameOver = false; win = false;

    // Coins placed on platforms / above ground
    const coinSpots = [
      [4,2],[5,2],[15,2],[16,2],
      [2,4],[3,4],[4,4],[9,4],[10,4],[11,4],[18,4],[19,4],[20,4],
      [4,7],[5,7],[6,7],[17,7],[18,7],[19,7],
      [1,10],[5,10],[9,10],[13,10],[18,10],[22,10],
      [12,2],[7,4],[14,7]
    ];
    coins = coinSpots.map(([c,r]) => ({
      x: c * TILE + 12, y: r * TILE + 10, w: 16, h: 16,
      taken: false, phase: Math.random() * Math.PI * 2
    }));
    totalCoins = coins.length;

    // Enemies patrol on ground / platforms
    enemies = [
      { x: 240, y: 460, w: 36, h: 30, vx: 1.2, dir: 1, minX: 40, maxX: 340, alive: true },
      { x: 560, y: 460, w: 36, h: 30, vx: 1.6, dir: -1, minX: 440, maxX: 680, alive: true },
      { x: 800, y: 460, w: 36, h: 30, vx: 1.4, dir: -1, minX: 720, maxX: 920, alive: true },
      { x: 360, y: 320, w: 36, h: 30, vx: 1.0, dir: 1, minX: 160, maxX: 260, alive: true, onPlat: true },
      { x: 680, y: 320, w: 36, h: 30, vx: 1.1, dir: -1, minX: 680, maxX: 780, alive: true
````
