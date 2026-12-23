// Mission In New York. The roof, the big jump, the street, then the Windows Boss.
// His screwdriver: be in the air when it reaches you, and it flies back and makes him leak.
// While he repairs the leak: jump on him. Three times.
G <- 2112;            // the street
EDGE <- 1152;         // where the roof ends
LEFT <- 4400;         // the arena
RIGHT <- 5190;
hp <- 3;
dir <- -1;            // where the boss looks: -1 is left

function side() { return dir < 0 ? "-left" : "-right"; }
function tx() { return Tux.get_x() + Tux.get_width() / 2; }
function feet() { return Tux.get_y() + Tux.get_height(); }
function air() { return feet() < G - 10; }
function bx() { return BOSS.get_x() + (dir < 0 ? 116 : 104); }
function by() { return BOSS.get_y() + 188; }
function face() { local m = bx(); dir = tx() < m ? -1 : 1; BOSS.set_pos(m - (dir < 0 ? 116 : 104), BOSS.get_y()); }
function look(a) { BOSS.set_action(a + side()); }
function go(o, x, y) { o.set_velocity(x, y); }
function hide(o) { go(o, 0, 0); o.set_visible(false); o.set_pos(100, 60); }
function abs_(v) { return v < 0 ? -v : v; }
function bar() { Text.set_text("WINDOWS BOSS: " + hp); }
function pow(x, y) { POW.set_pos(x - 40, y - 40); POW.set_visible(true); }
function dust(x) { DUST.set_pos(x - 130, G - 84); DUST.set_action(DUST.get_action() == "boom" ? "default" : "boom", 1); DUST.set_visible(true); }

// ---- error messages that fall from the sky. A red light on the ground shows where ----
seed <- 7;
function dice(n) { seed = (seed * 73 + 41) % 9973; return seed % n; }      // the game's own rand() does not work in the web version
E <- [];
errors <- false;
next_ <- 30;
function errors_tick()
{
  if (errors) {
    next_ -= 1;
    if (next_ <= 0) foreach (e in E) if (e.t < 0) {
      e.t = 0; e.x = tx() + Tux.get_velocity_x() * 0.55 + dice(90) - 45; next_ = hp == 1 ? 48 : 62;
      e.w.set_pos(e.x - 40, G - 10); e.w.set_visible(true); break;
    }
  }
  foreach (e in E) if (e.t >= 0) {
    e.t += 1;
    if (e.t == 38) { e.o.set_pos(e.x - 38, G - 620); e.o.set_visible(true); go(e.o, 0, 620); }
    if (e.t > 38) {
      local y = e.o.get_y();
      if (e.t < 120 && abs_(e.x - tx()) < 30 + Tux.get_width() / 2 && y + 54 > Tux.get_y() && y < feet() - 8) { e.t = 200; Tux.kill(false); }
      if (y > G - 58 || e.t >= 200) { if (e.t < 200) play_sound("sounds/thud.ogg"); hide(e.o); hide(e.w); e.t = -1; }
    }
  }
}
function errors_off() { errors = false; foreach (e in E) { hide(e.o); hide(e.w); e.t = -1; } }

// ---- waves that run along the ground when the boss lands: jump over them ----
waves <- 0;
function waves_go(x)
{
  waves = 110; WAVEL.set_pos(x - 60, G - 58); WAVER.set_pos(x + 4, G - 58); WAVEL.set_action("left"); WAVER.set_action("right");
  WAVEL.set_visible(true); WAVER.set_visible(true); go(WAVEL, -330, 0); go(WAVER, 330, 0);
}
function waves_tick()
{
  if (waves <= 0) return;
  waves -= 1;
  foreach (w in [WAVEL, WAVER]) {
    local x = w.get_x() + 28;
    if (x < LEFT - 10 || x > RIGHT + 20) { hide(w); continue; }
    if (x > LEFT - 10 && abs_(x - tx()) < 16 + Tux.get_width() / 2 && feet() > G - 38) { hide(w); Tux.kill(false); }
  }
  if (waves == 0) { hide(WAVEL); hide(WAVER); }
}

// in the arena the camera keeps both of them on the screen
camx <- 0; camy <- 0;
quake <- 0;
function shake(n) { quake = n; }
function arena_cam()
{
  local w = Camera.get_screen_width(), h = Camera.get_screen_height(), m = BOSS.is_visible() ? (tx() * 1.3 + bx() * 0.7) / 2 : tx(), a = LEFT - 80, b = RIGHT + 80 - w;
  local x = m - w * 0.5, y = 2240 - h; if (b < a) x = (a + b) / 2; else { if (x < a) x = a; if (x > b) x = b; }
  camx += (x - camx) * 0.08; camy += (y - camy) * 0.1; if (quake > 0) quake -= 1;
  Camera.set_pos(camx, camy - (quake % 4 < 2 ? 0 : quake * 0.6));
}

// one moment of the fight. Touching the boss hurts, landing on him while he is well only bounces you off
function tick(harm)
{
  wait(0.02);
  errors_tick(); waves_tick(); arena_cam();
  if (!harm) return;
  if (abs_(tx() - bx()) < 42 + Tux.get_width() / 2 && feet() > by() - 165 && Tux.get_y() < by() - 6) {
    if (Tux.get_velocity_y() > 0 && feet() < by() - 110) { play_sound("sounds/metal_hit.ogg"); Tux.set_velocity(tx() < bx() ? -260 : 260, -420); }
    else Tux.kill(false);
  }
}

function stroll(n)
{
  face(); look("walk");
  for (local i = 0; i < n; i += 1) {
    local d = tx() - bx(), v = 0;
    if (abs_(d) > 300) v = d < 0 ? -120 : 120; else if (abs_(d) < 190) v = d < 0 ? 90 : -90;
    if ((bx() < LEFT + 90 && v < 0) || (bx() > RIGHT - 70 && v > 0)) v = 0;
    go(BOSS, v, 0); if (i % 16 == 8 && v != 0) play_sound("sounds/stomp.wav"); tick(true);
  }
  go(BOSS, 0, 0); face();
}

// he jumps at you and shakes the ground
function pound()
{
  face(); look("windup"); play_sound("sounds/yeti_gna.wav");
  for (local i = 0; i < 26; i += 1) tick(true);
  local to = tx() + dir * -115; if (to < LEFT + 100) to = LEFT + 100; if (to > RIGHT - 100) to = RIGHT - 100;
  look("raise"); play_sound("sounds/jump.wav"); BOSS.enable_gravity(true); go(BOSS, (to - bx()) / 1.24, -620);
  for (local i = 0; i < 120; i += 1) { tick(true); if (BOSS.get_velocity_y() > 0 && by() > G - 14) break; }
  BOSS.enable_gravity(false); go(BOSS, 0, 0); BOSS.set_pos(BOSS.get_x(), G - 188);
  look("throw"); shake(20); play_sound("sounds/explosion.wav"); dust(bx()); waves_go(bx());
  for (local i = 0; i < 50; i += 1) tick(true);
  DUST.set_visible(false); face(); look("idle");
}

// true when the screwdriver came back and hit him
function throw_driver(speed, ready)
{
  face(); look("windup");
  for (local i = 0; i < ready; i += 1) tick(true);
  look("throw"); play_sound("sounds/dartfire.wav");
  local d = dir, y = G - 36;
  DRV.set_pos(bx() + d * 60 - 28, y - 28); DRV.set_visible(true); go(DRV, d * speed, 0);
  for (local i = 0; i < 260; i += 1) {
    tick(true);
    local x = DRV.get_x() + 28;
    if (abs_(x - tx()) < 24 + Tux.get_width() / 2) {
      if (air() && feet() > G - 190) {
        play_sound("sounds/metal_hit.ogg"); pow(x, y); shake(8); Tux.set_velocity(Tux.get_velocity_x(), -330);
        go(DRV, -d * 560, -150);
        for (local k = 0; k < 160; k += 1) {
          tick(false); x = DRV.get_x() + 28; if (k == 5) hide(POW);
          if ((bx() - x) * -d < 20) break;
        }
        hide(DRV); hide(POW); return true;
      }
      if (!air()) { hide(DRV); Tux.kill(false); return false; }
    }
    if (x < LEFT - 60 || x > RIGHT + 60) break;
  }
  hide(DRV); return false;
}

// he leaks and tries to fix it. true when you jumped on him in time
function repair(n)
{
  look("hurt"); shake(14); play_sound("sounds/explosion.wav");
  for (local i = 0; i < 18; i += 1) tick(false);
  look("leak"); play_sound("sounds/fizz.wav");
  PUD.set_pos(bx() + dir * 30 - 48, G - 9); PUD.set_visible(true);
  for (local i = 0; i < 30; i += 1) tick(false);
  look("repair");
  for (local i = 0; i < n; i += 1) {
    tick(false);
    if (i % 26 == 0) play_sound("sounds/turnkey.ogg");
    if (Tux.get_velocity_y() > 0 && air() && feet() > G - 150 && abs_(tx() - bx()) < 50 + Tux.get_width() / 2) {
      hp -= 1; bar(); play_sound("sounds/squish.wav"); look("stomped"); shake(10);
      Tux.set_velocity(tx() < bx() ? -220 : 220, -480);
      return true;
    }
  }
  return false;      // repaired
}

// ---- the camera follows somebody else than Tux ----
function cam_start() { camx = Camera.get_x(); camy = Camera.get_y(); Camera.set_mode("manual"); }
function cam_to(x, y, k)
{
  local w = Camera.get_screen_width(), h = Camera.get_screen_height(), ax = x - w * 0.5, ay = y - h * 0.45;
  if (ay > 2240 - h) ay = 2240 - h; if (ax < 0) ax = 0;
  camx += (ax - camx) * k; camy += (ay - camy) * k; Camera.set_pos(camx, camy);
}

// ---- from the roof down to the street ----
function big_jump()
{
  Tux.deactivate(); Tux.set_velocity(0, 0); start_cutscene(); Effect.sixteen_to_nine(0.4); cam_start();
  local x = tx() < EDGE - 16 ? tx() : EDGE - 16, y = feet() - 2;
  CUT.set_pos(x - 50, y - 98); CUT.set_action("hop"); CUT.set_visible(true); Tux.set_visible(false); Tux.set_ghost_mode(true);
  Tux.set_velocity(0, 0);
  // up on the ledge
  local t = 0.42; CUT.enable_gravity(true); go(CUT, (EDGE - 14 - x) / t, -500 * t - (y - 480) / t);
  play_sound("sounds/jump.wav");
  for (local s = 0.0; s < t; s += 0.02) { wait(0.02); cam_to(EDGE, 520, 0.08); }
  CUT.enable_gravity(false); go(CUT, 0, 0); CUT.set_pos(EDGE - 64, 382); CUT.set_action("stand-right"); play_sound("sounds/thud.ogg");
  for (local i = 0; i < 45; i += 1) { wait(0.02); cam_to(EDGE + 90, 600, 0.05); }       // he looks down
  CUT.set_action("crouch"); for (local i = 0; i < 16; i += 1) { wait(0.02); cam_to(EDGE + 90, 600, 0.05); }
  // and jumps
  play_sound("sounds/flip.wav"); CUT.set_action("spin"); CUT.enable_gravity(true); go(CUT, 172, -560);
  local fell = false;
  for (local i = 0; i < 400; i += 1) {
    wait(0.01);
    local cx = CUT.get_x() + 50, cy = CUT.get_y() + 60;
    cam_to(cx + 40, cy + (fell ? 110 : 0), fell ? 0.30 : 0.14);
    if (!fell && CUT.get_velocity_y() > 380) { fell = true; CUT.set_action("drop"); play_sound("sounds/fall.wav"); }
    if (cy + 38 > G - 24) break;
  }
  // the music starts when he lands
  CUT.enable_gravity(false); go(CUT, 0, 0); x = CUT.get_x() + 50; if (x < 1450) x = 1552; CUT.set_pos(x - 50, G - 98); CUT.set_action("crouch");      // 1552: when the scene is skipped
  play_music("/music/mission-ny/fight.music"); play_sound("sounds/explosion.wav"); dust(x); CRACK.set_pos(x - 100, G - 6); CRACK.set_visible(true);
  Tux.set_pos(x - 16, G - 64);
  for (local i = 0; i < 45; i += 1) { wait(0.02); cam_to(x, G - 60, 0.25); if (i < 24) Camera.set_pos(camx, camy + (i % 4 < 2 ? -1 : 1) * (24 - i) * 0.7); }
  CUT.set_action("stand-right"); wait(0.25);
  hide(CUT); DUST.set_visible(false); Tux.set_ghost_mode(false); Tux.set_pos(x - 16, G - 64); Tux.set_dir(true); Tux.set_visible(true); Tux.set_velocity(0, 0);
  Camera.set_mode("normal"); end_cutscene(); Effect.four_to_three(0.3); Tux.activate();
  Level.set_respawn_pos("main", x - 16, G - 70);
}

function mission()
{
  foreach (o in [BOSS, FALL, DRV, POW, BRAWL, CUT, PUD, WALLL, WALLR, DUST, CRACK, CRACK2, WAVEL, WAVER, ERR0, ERR1, ERR2, WARN0, WARN1, WARN2, BLUE]) o.enable_gravity(false);
  E.clear(); foreach (p in [[ERR0, WARN0], [ERR1, WARN1], [ERR2, WARN2]]) E.append({ o = p[0], w = p[1], t = -1, x = 0 });
  Tux.set_sprite("images/mission-ny/tux/tux.sprite");
  if (Tux.get_bonus() == "none") Tux.set_bonus("grow");
  Text.set_anchor_point(1); Text.set_anchor_offset(0, 70);
  if (Tux.get_y() < 1000) {
    Text.set_text("MISSION IN NEW YORK"); Text.fade_in(1.5);
    local n = 0;
    while (tx() < EDGE - 76) { wait(0.02); n += 1; if (n == 220) Text.fade_out(1); }
    if (n < 220) Text.fade_out(0.3);
    big_jump();
  } else { wait(0.4); play_music("/music/mission-ny/fight.music"); }      // after a restart, once the game has put its own music on

  // the street. Error messages rain down on the second half
  while (tx() < 4540) { wait(0.02); errors = tx() > 3240 && tx() < 4080; errors_tick(); }
  errors_off();

  // here he comes, from above
  cam_start();
  Level.set_respawn_pos("main", 4180, G - 70);
  WALLL.set_pos(4320, G - 850); WALLR.set_pos(5198, G - 850); WALLL.set_visible(true); WALLR.set_visible(true);
  go(WALLL, 0, 900); go(WALLR, 0, 900);
  while (WALLL.get_y() < G - 254) { wait(0.02); arena_cam(); }
  go(WALLL, 0, 0); go(WALLR, 0, 0); WALLL.set_pos(4320, G - 254); WALLR.set_pos(5198, G - 254); WALLL.set_solid(true); WALLR.set_solid(true);
  shake(16); play_sound("sounds/thud.ogg"); for (local i = 0; i < 25; i += 1) tick(false);
  dir = -1; BOSS.set_pos(4830, G - 1000); look("raise"); BOSS.set_visible(true); BOSS.enable_gravity(true);
  WARN0.set_pos(4906, G - 10); WARN0.set_visible(true); play_sound("sounds/fall.wav");
  for (local i = 0; i < 150 && by() < G - 16; i += 1) tick(true);
  BOSS.enable_gravity(false); go(BOSS, 0, 0); BOSS.set_pos(4830, G - 188); hide(WARN0);
  CRACK2.set_pos(bx() - 100, G - 6); CRACK2.set_visible(true); dust(bx()); shake(32); play_sound("sounds/explosion.wav"); play_sound("sounds/yeti_roar.wav");
  face(); look("raise"); Text.set_anchor_offset(0, 50); bar(); Text.fade_in(0.3);
  for (local i = 0; i < 50; i += 1) tick(true);
  DUST.set_visible(false);

  while (hp > 0) {
    errors = hp == 1;
    stroll(hp == 3 ? 40 : 34);
    if (hp < 3) pound();
    errors = false;
    if (!throw_driver(280 + (3 - hp) * 55, hp == 1 ? 20 : 26)) { if (hp > 1 || !throw_driver(420, 14)) continue; }
    errors_off();
    if (repair(hp == 1 ? 150 : 200)) {
      for (local i = 0; i < 40; i += 1) tick(false);
      if (hp > 0) { PUD.set_visible(false); face(); look("raise"); play_sound("sounds/yeti_gna.wav"); for (local i = 0; i < 25; i += 1) tick(false); }
    } else { PUD.set_visible(false); look("idle"); play_sound("sounds/upgrade.wav"); for (local i = 0; i < 25; i += 1) tick(false); }
  }
  ending();
}

function ending()
{
  while (air()) { wait(0.02); arena_cam(); }
  Camera.set_mode("normal");
  Text.fade_out(0.2); hide(PUD); errors_off();
  Tux.deactivate(); Tux.set_velocity(0, 0); start_cutscene(); Effect.sixteen_to_nine(0.5); wait(0.4);
  face(); local d = dir, x = tx();
  CUT.set_pos(x - 50, G - 100); CUT.set_action(d < 0 ? "stand-right" : "stand-left"); CUT.set_visible(true); Tux.set_visible(false);
  // he has had enough
  look("raise"); play_sound("sounds/yeti_roar.wav"); Camera.shake(0.5, 5, 5);
  Text.set_anchor_offset(0, 120); Text.set_text("\"YOU CANNOT UNINSTALL ME!\""); Text.fade_in(0.2); wait(1.8); Text.fade_out(0.2);
  look("walk"); go(BOSS, d * 420, 0);
  for (local i = 0; i < 150 && (tx() - bx()) * d > 60; i += 1) wait(0.02);
  go(BOSS, 0, 0);
  // Tux gets beaten up
  CUT.set_visible(false); BOSS.set_visible(false);
  BRAWL.set_pos(x - 120, G - 172); BRAWL.set_visible(true);
  local hits = ["sounds/thud.ogg", "sounds/kick.wav", "sounds/hurt.wav", "sounds/thud.ogg", "sounds/metal_hit.ogg", "sounds/stomp.wav"];
  for (local i = 0; i < 13; i += 1) { go(BRAWL, (i % 2 ? -90 : 90), 0); play_sound(hits[i % 6]); if (i % 3 == 0) Camera.shake(0.15, 4, 4); wait(0.22); }
  hide(BRAWL); BOSS.set_visible(true);
  // the last punch throws him to the side where there is room
  local out = x > (LEFT + RIGHT) / 2 ? -1 : 1; dir = out;
  BOSS.set_pos(x - out * 40 - (dir < 0 ? 116 : 104), G - 188); look("punch");
  CUT.set_pos(x + out * 40 - 50, G - 120); CUT.set_action(out > 0 ? "fly-right" : "fly-left"); CUT.set_visible(true);
  pow(x + out * 50, G - 80); play_sound("sounds/kick.wav"); Camera.shake(0.3, 8, 8);
  CUT.enable_gravity(true); go(CUT, out * 210, -470); wait(0.15); hide(POW);
  for (local i = 0; i < 200 && !(CUT.get_velocity_y() > 0 && CUT.get_y() > G - 108); i += 1) { Tux.set_pos(CUT.get_x() + 34, G - 64); wait(0.02); }
  CUT.enable_gravity(false); go(CUT, 0, 0); x = CUT.get_x() + 50; CUT.set_pos(x - 50, G - 98);
  CUT.set_action(out > 0 ? "down-right" : "down-left"); play_sound("sounds/thud.ogg"); Camera.shake(0.3, 6, 6); wait(1.4);
  // the boss comes over to finish him
  look("walk"); go(BOSS, out * 95, 0);
  for (local i = 0; i < 300 && (x - bx()) * out > 128; i += 1) { wait(0.02); if (i % 14 == 0) play_sound("sounds/stomp.wav"); }
  go(BOSS, 0, 0); look("raise"); play_sound("sounds/yeti_gna.wav");
  Text.set_text("\"GAME OVER, PENGUIN!\""); Text.fade_in(0.2); wait(1.6);
  // and then...
  look("glitch"); play_sound("sounds/lightning.wav"); wait(0.7); Text.fade_out(0.1); play_sound("sounds/sizzle.ogg"); wait(0.8);
  look("bsod"); stop_music(0.2); play_sound("sounds/switch.ogg"); wait(2.6);     // silence, like in the film
  local fx = BOSS.get_x(); hide(BOSS);
  FALL.set_pos(fx - (out < 0 ? 20 : 180), G - 20 - 188); Tux.set_pos(x - out * 130, G - 64); FALL.set_visible(true); FALL.set_action(out < 0 ? "go" : "go-l"); wait(0.48); FALL.set_action(out < 0 ? "flat" : "flat-l");
  play_sound("sounds/explosion.wav"); Camera.shake(0.6, 10, 10); wait(1.6);
  // Tux is still here
  CUT.set_action(out > 0 ? "up-right" : "up-left", 1); wait(1.7);
  hide(CUT); Tux.set_pos(x - 16, G - 64); Tux.set_dir(out < 0); Tux.set_visible(true); 
  play_music("/music/mission-ny/end.music"); Tux.do_cheer();
  Text.set_text("MISSION COMPLETE"); Text.fade_in(0.3); wait(3.2); Text.fade_out(0.2); wait(0.3);
  // the credits
  BLUE.set_pos(Camera.get_x() - 60, Camera.get_y() - 60); BLUE.set_visible(true); Tux.set_visible(false); Text.set_anchor_point(4); Text.set_anchor_offset(0, 0); Text.set_centered(true); Text.set_visible(false); end_cutscene(); Effect.four_to_three(0.01); wait(0.1);
  foreach (s in ["Based on the animation\nKILLER TUX\nby Čeněk Štrichel", "Robot, alley and Tux's outfit\nredrawn from his film\nwith his permission", "Music from FREEDOOM\nLola \"BlueWorrior\" Harvey\nKorp, Stratos", "Built on the game\nSUPERTUX\nby the SuperTux Team"]) { Text.set_text(s); Text.fade_in(0.15); wait(2.3); Text.fade_out(0.15); wait(0.25); }
  Effect.fade_out(0.6); wait(0.8);
  print("MISSION DONE\n");
  Level.finish(true);
}
