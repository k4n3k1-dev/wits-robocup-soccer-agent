from operator import itemgetter
_key0 = itemgetter(0)
_key1 = itemgetter(1)
_key2 = itemgetter(2)
_key3 = itemgetter(3)
_key4 = itemgetter(4)
_key5 = itemgetter(5)
from math import sqrt

def restart_screen(team, actions, observation):
    players = sorted(range(1, len(team._MP)), key=lambda i: team._MP[i][0])
    backs, fronts = (players[:2], players[2:])
    for group, tx, spread in ((backs, -23.0, 4.0), (fronts, -max(10.0, team.CCR + 2.5), 4.0)):
        order = sorted(group, key=lambda i: team._MP[i][1])
        for index, i in enumerate(order):
            ty = spread if index else -spread
            actions[i] = {'movement': team.move(i, tx, ty, True)}
    return actions
from math import hypot, sqrt, atan2, cos, sin, log, ceil
from bisect import bisect_left as _bisect_left
from soccer import TeamController

def norm(x, y):
    d = sqrt(x * x + y * y)
    return (x / d, y / d) if d > 1e-09 else (0.0, 0.0)

def clip(x, a, b):
    return a if x < a else b if x > b else x
import os as _os0
_EFF_ALL = bool(int(_os0.environ.get('EFF_ALL', 0)))
_CRUISE = bool(int(_os0.environ.get('CRUISE', 1)))
_CRUISE_X = float(_os0.environ.get('CRUISE_X', -10.0))
_KICK_CRUISE_LEAD = int(_os0.environ.get('KC_LEAD', 3))
_QUIET_WINDOW = int(_os0.environ.get('QW', 12))
_EFF_X = float(_os0.environ.get('EFF_X', -10.0))
X_KPMIN = 3.0
X_KPMAX = 4.0
X_COVD = 9.0
X_COVMAX = 3.0
X_SADD = 0.5
X_CLOSE = -0.3
X_CLOSE_P = -0.3
X_SCREEN = 1

class MyTeam(TeamController):
    name = 'Morare_Bokgoshi'
    version = 'v18-blocker-screen'
    EARLY_TOUCH = True
    REPAIR_TOUCH = False
    LOCK_HARD_TOUCH = False
    TOUCH_ZONE = 'all'
    KO_WAIT = 45
    KO_X = 14.0
    KO_Y = 12.0
    KO_COVER = -14.0
    PASS_SPEED = 29.5
    PASS_PRESS = 7.0
    PASS_VAL = 22.0
    PASS_ROOM = 1.0
    SHOT_ADD = 0.0
    LEAD_MODE = 0
    SHOT_SET = (-1.0, -0.67, -0.33, 0.0, 0.33, 0.67, 1.0)
    CARRY_SET = (0.0, -0.5, 0.5, -1.0, 1.0, -1.5, 1.5)
    PASS_FRACS = (0.0, 0.5)
    OUTLET = 1
    RACE_STEP = 3
    KP_FAR = 24.0
    KP_SLOPE = 0.3
    KP_MIN = 3.0
    KP_MAX = 4.0
    KP_BODY = 1.9
    KP_CALM = 8.0
    KP_GAIN = 2.0
    KP_DIST = 1
    KP_DIST_PRESS = 8.0
    PM_PASS = 1
    PM_LEAD = 1.0
    PM_SPACE = 9.0
    PM_R = 2.2
    PM_MARGIN = 0.4
    PM_DGAP = 4
    PM_TH = 1.0
    PM_PRESS = 3.0
    PM_MAXD = 42.0
    PX_SUPPORT = 0
    KP_PM = 1
    PM_SPACE2 = 13.0
    PK_SHOT = 1
    PK_N = 4
    PK_X = 0.0
    PRESS2 = 0
    PRESS2_X = 50.0
    MARK_W = 0.78
    SUP_HI = 24.0
    SUP_LO = 14.0
    SUP_Y = 14.0

    def __init__(self):
        self._phys = False
        self.reset(0)

    def reset(self, seed):
        self._duel_wait_tick = -1000
        self._early_touches = 0
        self._touch_repairs = 0
        self._last_emergency_block_tick = -10000
        self._last_emergency_block_player = None
        self._own_restart_tick = None
        self._restart_tick = None
        self._fast_restart_threat = False
        self._restart_score = None
        self._restart_seen_tick = -10000
        self._previous_opp_score = 0
        self._receiver = None
        self._pass_tick = -1000
        self._last_possession = None
        self._loss_tick = -10000
        self._race_arrival_tick = 1
        self._cycle_kicks = []
        self._cycle_score = None
        self._cycle_until = -1
        self._cycle_interventions = 0
        self._cycle_hold_shot = False
        self._fast_last_full = -100000
        self._fast_score = None
        self._fast_ct = None
        self._fast_ball = None
        self._fast_actions = {}
        self._support_intents = {}
        self._support_chaser = None
        self._efficient_attack = False
        self._cruise = False
        self._fast_frames = 0
        self._full_frames = 0
        self._race_memo = None

    def initial_formation(self, field):
        return None

    def _init_physics(self, o):
        f = o.field
        hz = float(o.simulation_hz())
        dt = 1.0 / hz
        drag = float(getattr(f, 'ball_friction', 0.985))
        damping = 0.9
        H = 60
        bp = [0.0] * (60 + 1)
        bd = [1.0] * (60 + 1)
        pc = [0.0] * (60 + 1)
        pa = [0.0] * (60 + 1)
        term = 1.0
        dist = 0.0
        for k in range(1, 60 + 1):
            dist += dt * term
            bp[k] = dist
            term *= drag
            bd[k] = term
        term = 0.9
        coast = 0.0
        unit_v = 0.0
        unit_x = 0.0
        for k in range(1, 60 + 1):
            coast += dt * term
            pc[k] = coast
            term *= 0.9
            unit_v = 0.9 * unit_v + dt
            unit_x += unit_v * dt
            pa[k] = unit_x
        self.BP = bp
        self.BD = bd
        self.PC = pc
        self.PA = pa
        self.HZ = o.simulation_hz()
        self.HZF = hz
        self.DT = 1.0 / o.simulation_hz()
        self.DRAG = getattr(f, 'ball_friction', 0.985)
        self.MS = f.max_speed
        self.ACC = f.acceleration
        self.KR = f.kick_range
        self.KI = f.kick_impulse
        self.KI2 = f.kick_impulse ** 2
        self.BR = f.ball_radius
        self.PR = f.player_radius
        self.W = f.width
        self.H = f.height
        self.GW = f.goal_width
        self.CCR = f.centre_circle_radius
        self.MYG = o.my_goal[0]
        self.OPG = o.opponent_goal[0]
        self.RAD = f.kick_range * 0.88
        self.KR2 = (f.kick_range + 0.01) ** 2
        self.WALLX = f.width / 2 - f.ball_radius
        self.WALLY = f.height / 2 - f.ball_radius
        d_ = self.DRAG
        self.HORIZON40 = self.DT * (1.0 - d_ ** 40) / (1.0 - d_)
        self._SHOT_STEPS = [()]
        self._PASS_STEPS = [()]
        self._RUN_CAP = [self.MS * (k / self.HZF) for k in range(61)]
        shot_parts = [None] + [(k, bp[k], pc[max(0, k - 2)], self.ACC * pa[max(0, k - 2)], self.MS * max(0, k - 2) * dt) for k in range(1, 61)]
        pass_parts = [None] + [(k, bp[k], pc[k - 1], self.ACC * pa[k - 1], self.MS * (k - 1) / self.HZF) for k in range(1, 61)]
        for arrival in range(1, 61):
            shot_ticks = list(range(1, arrival + 1, 2))
            if shot_ticks[-1] != arrival:
                shot_ticks.append(arrival)
            self._SHOT_STEPS.append(tuple((shot_parts[k] for k in shot_ticks)))
            pass_ticks = list(range(2, arrival + 1, 2))
            if not pass_ticks or pass_ticks[-1] != arrival:
                pass_ticks.append(arrival)
            self._PASS_STEPS.append(tuple((pass_parts[k] for k in pass_ticks)))
        self._AP = [self.ACC * v for v in self.PA]
        self._RACE_TIMES = []
        for i in range(3, 61, 3):
            t = i * self.DT
            maximum = self.MS * t + self.RAD
            self._RACE_TIMES.append((i, self.BP[i], t, maximum * maximum))
        self._RACE_G = [(dist_, self.MS * t_) for i_, dist_, t_, mm_ in self._RACE_TIMES]
        ks = [None, None]
        for lo_ in range(2, 61):
            ks.append([(k, bp[k], pc[k - 1], self.ACC * pa[k - 1], self.MS * (k - 1) * self.DT) for k in range(1, lo_) if not (k % 2 == 0 and k < lo_ - 2)])
        ks[1] = []
        self._KEEPER_KS = ks
        self._CAPR = [c_ + self.RAD for c_ in self._RUN_CAP]
        self._CARRY_STEPS = [(k, self.BP[k], self.MS * k * self.DT, self.PC[k], self.ACC * self.PA[k]) for k in (1, 3, 5)]
        self._phys = True

    def move(self, i, tx, ty, avoid=False):
        x, y, pvx, pvy = self._MP[i]
        dx = tx - x
        dy = ty - y
        if avoid:
            d = sqrt(dx * dx + dy * dy)
            if d > 2:
                ux = dx / d
                uy = dy / d
                j = 0
                for qx, qy, _a, _b in self._MP:
                    if j != i:
                        ox = qx - x
                        oy = qy - y
                        along = ox * ux + oy * uy
                        if 0 < along < 4:
                            across = ox * uy - oy * ux
                            if abs(across) < 2.3:
                                turn = 1 if across >= 0 else -1
                                dx += -uy * turn * (4 - along) * 1.3
                                dy += ux * turn * (4 - along) * 1.3
                    j += 1
        dx = dx * 2.5 - pvx * 0.5
        dy = dy * 2.5 - pvy * 0.5
        scale = sqrt(dx * dx + dy * dy)
        if scale < 1.0:
            return (dx, dy)
        return (dx / scale, dy / scale)

    def strike(self, tx, ty, speed, movement=(0.0, 0.0)):
        bx, by, vx, vy = self._B
        _unit1x = tx - bx
        _unit1y = ty - by
        _unit1d = sqrt(_unit1x * _unit1x + _unit1y * _unit1y)
        if _unit1d > 1e-09:
            ux = _unit1x / _unit1d
            uy = _unit1y / _unit1d
        else:
            ux = 0.0
            uy = 0.0
        impulse = self.KI
        parallel = vx * ux + vy * uy
        sideways = vx * vx + vy * vy - parallel * parallel
        available = parallel + sqrt(_v7_bound_b1 if 0.0 < (_v7_bound_b1 := (impulse * impulse - sideways)) else 0.0)
        speed = _v7_bound_b3 if (_v7_bound_a3 := speed) > (_v7_bound_b3 := (_v7_bound_b2 if 0.1 < (_v7_bound_b2 := available) else 0.1)) else _v7_bound_a3
        kx = ux * speed - vx
        ky = uy * speed - vy
        power = _v7_bound_b4 if 1.0 > (_v7_bound_b4 := (sqrt(kx * kx + ky * ky) / impulse)) else 1.0
        return {'movement': movement, 'kick_direction': norm(kx, ky), 'kick_power': power}

    def _launch_velocity(self, action):
        vx, vy = self._B[2:]
        power = 0.0 if (_v7_clip_x1 := action.get('kick_power', 0.0)) < 0.0 else 1.0 if _v7_clip_x1 > 1.0 else _v7_clip_x1
        dx, dy = action.get('kick_direction', (0.0, 0.0))
        _unit2x = dx
        _unit2y = dy
        _unit2d = sqrt(_unit2x * _unit2x + _unit2y * _unit2y)
        if _unit2d > 1e-09:
            dx = _unit2x / _unit2d
            dy = _unit2y / _unit2d
        else:
            dx = 0.0
            dy = 0.0
        _v7_KI = self.KI
        vx += dx * power * _v7_KI
        vy += dy * power * _v7_KI
        speed = sqrt(vx * vx + vy * vy)
        if speed > 30.0:
            vx *= 30.0 / speed
            vy *= 30.0 / speed
        return (vx, vy)

    def _own_goal_path(self, vx, vy, position=None):
        bx, by = self._B[:2] if position is None else position
        plane = self.MYG
        _v7_DRAG = self.DRAG
        _v7_DT = self.DT
        if vx >= -0.01 or bx + vx * _v7_DT / (1.0 - _v7_DRAG) > plane:
            return False
        distance_time = _v7_bound_b1 if 0.0 < (_v7_bound_b1 := ((plane - bx) / vx)) else 0.0
        remaining = _v7_bound_b2 if 1e-15 < (_v7_bound_b2 := (1.0 - distance_time * (1.0 - _v7_DRAG) / _v7_DT)) else 1e-15
        ticks = _v7_bound_b3 if 1 < (_v7_bound_b3 := ceil(log(remaining) / log(_v7_DRAG))) else 1
        travel = _v7_DT * (1.0 - _v7_DRAG ** ticks) / (1.0 - _v7_DRAG)
        gy = by + vy * travel
        mouth = self.GW * 0.5 + 0.15
        _v7_WALLY = self.WALLY
        if abs(gy) <= _v7_WALLY:
            return abs(gy) <= mouth
        x, y = (bx, by)
        for _ in range(800 if (_v7_bound_a4 := (ticks + 1)) > 800 else _v7_bound_a4):
            x += vx * _v7_DT
            y += vy * _v7_DT
            if abs(y) > _v7_WALLY:
                y = _v7_clip_lo5 if (_v7_clip_x5 := y) < (_v7_clip_lo5 := (-_v7_WALLY)) else _v7_clip_hi5 if _v7_clip_x5 > (_v7_clip_hi5 := _v7_WALLY) else _v7_clip_x5
                vy *= -0.75
            if x <= plane:
                return abs(y) <= mouth
            vx *= _v7_DRAG
            vy *= _v7_DRAG
            if sqrt(vx * vx + vy * vy) < 0.01:
                break
        return False

    def _clearance_body_steps(self, movement, kicker):
        x, y = self._B[:2]
        bodies = [(j, list(q)) for j, q in enumerate(self._MP) if sqrt((q[0] - x) * (q[0] - x) + (q[1] - y) * (q[1] - y)) < 12.0]
        steps = []
        _v7_ACC = self.ACC
        _v7_DT = self.DT
        _v7_H = self.H
        _v7_MS = self.MS
        _v7_PR = self.PR
        for _ in range(5):
            frame = []
            for j, q in bodies:
                mx, my = movement if j == kicker else (0.0, 0.0)
                q[2] = q[2] * 0.9 + mx * _v7_ACC * _v7_DT
                q[3] = q[3] * 0.9 + my * _v7_ACC * _v7_DT
                speed = sqrt(q[2] * q[2] + q[3] * q[3])
                if speed > _v7_MS:
                    q[2] *= _v7_MS / speed
                    q[3] *= _v7_MS / speed
                q[0] = _v7_clip_lo1 if (_v7_clip_x1 := (q[0] + q[2] * _v7_DT)) < (_v7_clip_lo1 := (self.MYG + _v7_PR)) else _v7_clip_hi1 if _v7_clip_x1 > (_v7_clip_hi1 := (self.OPG - _v7_PR)) else _v7_clip_x1
                q[1] = _v7_clip_lo2 if (_v7_clip_x2 := (q[1] + q[3] * _v7_DT)) < (_v7_clip_lo2 := (-_v7_H * 0.5 + _v7_PR)) else _v7_clip_hi2 if _v7_clip_x2 > (_v7_clip_hi2 := (_v7_H * 0.5 - _v7_PR)) else _v7_clip_x2
                frame.append(tuple(q))
            steps.append(frame)
        return steps

    def _early_deflection_danger(self, vx, vy, movement, kicker, body_steps=None):
        x, y = self._B[:2]
        _v7_MYG = self.MYG
        if x > _v7_MYG + 15.0:
            return False
        if body_steps is None:
            body_steps = self._clearance_body_steps(movement, kicker)
        _v7_BR = self.BR
        radius = self.PR + _v7_BR
        _v7_DRAG = self.DRAG
        _v7_DT = self.DT
        _v7_WALLY = self.WALLY
        for frame in body_steps:
            x += vx * _v7_DT
            y += vy * _v7_DT
            for q in frame:
                dx, dy = (x - q[0], y - q[1])
                distance = sqrt(dx * dx + dy * dy)
                if 1e-06 < distance < radius:
                    nx, ny = (dx / distance, dy / distance)
                    closing = (vx - q[2]) * nx + (vy - q[3]) * ny
                    x, y = (q[0] + nx * radius, q[1] + ny * radius)
                    if closing < 0.0:
                        vx -= 1.25 * closing * nx
                        vy -= 1.25 * closing * ny
                    if x <= _v7_MYG and abs(y) <= self.GW * 0.5 + _v7_BR or self._own_goal_path(vx, vy, (x, y)):
                        return True
            if abs(y) > _v7_WALLY:
                y = _v7_clip_lo1 if (_v7_clip_x1 := y) < (_v7_clip_lo1 := (-_v7_WALLY)) else _v7_clip_hi1 if _v7_clip_x1 > (_v7_clip_hi1 := _v7_WALLY) else _v7_clip_x1
                vy *= -0.75
            vx *= _v7_DRAG
            vy *= _v7_DRAG
        return False

    def _guard_own_goal(self, action, kicker=None):
        _v7_MYG = self.MYG
        if self._B[0] > _v7_MYG + 35.0:
            return action
        if not action.get('kick_power', 0.0):
            return action
        vx, vy = self._launch_velocity(action)
        movement = action.get('movement', (0.0, 0.0))
        body_steps = self._clearance_body_steps(movement, kicker) if self._B[0] <= _v7_MYG + 15.0 else ()
        if not (self._own_goal_path(vx, vy) or self._early_deflection_danger(vx, vy, movement, kicker, body_steps)):
            return action
        best = None
        best_score = -1000000000.0
        _v7_BP = self.BP
        for power in (1.0, 0.75, 0.5):
            for index in range(24):
                angle = index * (2.0 * 3.141592653589793 / 24.0)
                trial = {'movement': movement, 'kick_direction': (cos(angle), sin(angle)), 'kick_power': power}
                wx, wy = self._launch_velocity(trial)
                if 2.0 * wx + 8.0 <= best_score or self._own_goal_path(wx, wy):
                    continue
                ex = self._B[0] + wx * _v7_BP[5]
                ey = self._B[1] + wy * _v7_BP[5]
                space = min((sqrt((q[0] + q[2] * 0.25 - ex) * (q[0] + q[2] * 0.25 - ex) + (q[1] + q[3] * 0.25 - ey) * (q[1] + q[3] * 0.25 - ey)) for q in self._OP))
                score = 2.0 * wx + (8.0 if (_v7_bound_a1 := space) > 8.0 else _v7_bound_a1) - (_v7_bound_b2 if 0.0 < (_v7_bound_b2 := (abs(ey) - self.WALLY + 2.0)) else 0.0)
                if score > best_score and (not self._early_deflection_danger(wx, wy, movement, kicker, body_steps)):
                    best, best_score = (trial, score)
        if best is not None:
            self._receiver = None
            self._pass_tick = -1000
            return best
        if not self._own_goal_path(self._B[2], self._B[3]):
            self._receiver = None
            self._pass_tick = -1000
            return {'movement': movement}
        return {'movement': movement, 'kick_direction': norm(-self._B[2], -self._B[3]), 'kick_power': 1.0}

    def _opponent_first_touch(self, horizon=40):
        x, y, vx, vy = self._B
        _v7_DRAG = self.DRAG
        _v7_DT = self.DT
        _v7_KR = self.KR
        _v7_WALLY = self.WALLY
        for tick in range(horizon + 1):
            if tick % 2 == 0:
                lim = self.MS * tick * _v7_DT + _v7_KR
                lim2 = lim * lim * 1.0000001
                for q in self._OP:
                    ddx = q[0] - x
                    ddy = q[1] - y
                    if ddx * ddx + ddy * ddy > lim2:
                        continue
                    distance = sqrt(ddx * ddx + ddy * ddy)
                    if distance <= _v7_KR:
                        return tick
                    if distance <= self.MS * tick * _v7_DT + _v7_KR:
                        if self._arrival(q, x, y, _v7_bound_b1 if 1 < (_v7_bound_b1 := tick) else 1) <= tick:
                            return tick
            x += vx * _v7_DT
            y += vy * _v7_DT
            if abs(y) > _v7_WALLY:
                y = _v7_clip_lo2 if (_v7_clip_x2 := y) < (_v7_clip_lo2 := (-_v7_WALLY)) else _v7_clip_hi2 if _v7_clip_x2 > (_v7_clip_hi2 := _v7_WALLY) else _v7_clip_x2
                vy *= -0.75
            if x < self.MYG:
                break
            vx *= _v7_DRAG
            vy *= _v7_DRAG
        return horizon + 5

    def _carry_contact_margin(self, vx, vy, margin=20.0):
        B = self._B
        bx = B[0]
        by = B[1]
        KR = self.KR
        last = self._CARRY_STEPS[-1]
        reach_out = margin + KR + last[2] + sqrt(vx * vx + vy * vy) * last[1]
        reach_out = reach_out * reach_out * 1.000001 + 1e-09
        OP = []
        for q in self._OP:
            dx = bx - q[0]
            dy = by - q[1]
            if dx * dx + dy * dy <= reach_out:
                OP.append(q)
        if not OP:
            return margin
        for k, ball_part, cap, coast, accelerate in self._CARRY_STEPS:
            x = bx + vx * ball_part
            y = by + vy * ball_part
            for qx, qy, qvx, qvy in OP:
                dx = x - qx
                dy = y - qy
                lim = margin + KR + cap
                if lim > 0.0 and dx * dx + dy * dy > lim * lim * 1.0000001:
                    continue
                distance = sqrt(dx * dx + dy * dy)
                toward = (dx * qvx + dy * qvy) / (distance if 0.01 < distance else 0.01)
                reach = toward * coast + accelerate
                if cap > reach:
                    pass
                else:
                    reach = cap
                v = distance - KR - (reach if 0.0 < reach else 0.0)
                if margin > v:
                    margin = v
        return margin

    def lane(self, tx, ty, speed, shot_reach=4.0, cap=100.0, reject_below=-1e+100):
        _v7_OPG = self.OPG
        if tx > _v7_OPG and shot_reach > 0.0:
            return self._flight_shot_room(tx, ty, speed, shot_reach)
        bx, by, bvx, bvy = self._B
        dx, dy = (tx - bx, ty - by)
        length = sqrt(dx * dx + dy * dy)
        if length < 0.1:
            return -10.0
        ux, uy = (dx / length, dy / length)
        along_speed = bvx * ux + bvy * uy
        sideways = bvx * bvx + bvy * bvy - along_speed * along_speed
        spare = self.KI2 - sideways
        attainable = along_speed + sqrt(spare if spare > 0.0 else 0.0)
        if attainable < speed:
            speed = attainable
        if speed > 30.0:
            speed = 30.0
        if speed < 0.1:
            speed = 0.1
        reachf = shot_reach if tx > _v7_OPG else 1.5
        room = cap
        lim = length + 1
        data = self._lane_data
        if data is None:
            data = []
            for px, py, vx, vy in self._OP:
                px4, py4 = (px + vx * 0.4, py + vy * 0.4)
                data.append((px, py, vx, vy, px - bx, py - by, px4, py4, px4 - bx, py4 - by))
            self._lane_data = data
        for px, py, vx, vy, rx, ry, px4, py4, rx4, ry4 in data:
            player_reach = reachf
            if shot_reach == 0.0 and tx > _v7_OPG and (px <= _v7_OPG - 5.0 or abs(py) >= self.GW * 0.5 + 2.0 or sqrt(vx * vx + vy * vy) >= 1.0):
                player_reach = 4.5
            along = rx * ux + ry * uy
            if along < -0.5 or along > lim:
                continue
            remaining = 1.0 - (along if along > 0.0 else 0.0) * 0.3 / speed
            t = -log(remaining if remaining > 0.01 else 0.01) / 0.30227
            lead = t if t < 0.4 else 0.4
            if lead == 0.4:
                px, py = (px4, py4)
                a = rx4 * ux + ry4 * uy
            else:
                px += vx * lead
                py += vy * lead
                a = (px - bx) * ux + (py - by) * uy
            a = 0.0 if a < 0.0 else length if a > length else a
            gap = sqrt((px - (bx + a * ux)) * (px - (bx + a * ux)) + (py - (by + a * uy)) * (py - (by + a * uy)))
            wait = t - 0.2
            v = gap - 1.45 - player_reach * (wait if wait > 0.0 else 0.0)
            if v < room:
                room = v
                if room <= reject_below:
                    return room
        return room

    def _flight_shot_room(self, tx, ty, speed, shot_reach, launch=None, reject_below=-1e+100):
        if launch is None:
            vx, vy = self._launch(tx, ty, speed)
        else:
            vx, vy = launch
        B = self._B
        bx = B[0]
        by = B[1]
        if vx <= 0.01:
            return -100.0
        karr = self._shot_arrival_tick(tx, ty, speed)
        if karr > 60:
            return -100.0
        room = 20.0
        flight_squared = vx * vx + vy * vy
        flight_time = self.BP[karr]
        maximum_reach = self.MS * (karr - 2 if 0 < karr - 2 else 0) * self.DT
        radius_kick = self.KR
        radius_body = self.PR + self.BR
        contact_radius = radius_body if radius_kick < radius_body else radius_kick
        cooldowns = None
        path = None
        index = -1
        for qx, qy, qvx, qvy in self._OP:
            index += 1
            rx = qx - bx
            ry = qy - by
            along = (rx * vx + ry * vy) / flight_squared
            if along < 0.0:
                along = 0.0
            elif along > flight_time:
                along = flight_time
            ex = rx - vx * along
            ey = ry - vy * along
            lim = room + 1e-09 + contact_radius + maximum_reach
            if lim > 0.0 and ex * ex + ey * ey > lim * lim * 1.0000001:
                continue
            if sqrt(ex * ex + ey * ey) - contact_radius - maximum_reach > room + 1e-09:
                continue
            if path is None:
                path = [(k, bx + vx * ball_part, by + vy * ball_part, coast, accelerate, cap) for k, ball_part, coast, accelerate, cap in self._SHOT_STEPS[karr]]
                cooldowns = self._op_cooldowns()
            cooldown = cooldowns[index]
            for k, x, y, coast, accelerate, cap in path:
                dx = x - qx
                dy = y - qy
                radius = radius_kick if cooldown < k else radius_body
                lim = room + radius + cap
                if lim > 0.0 and dx * dx + dy * dy > lim * lim * 1.0000001:
                    continue
                distance = sqrt(dx * dx + dy * dy)
                if distance - radius - cap >= room:
                    continue
                toward = (dx * qvx + dy * qvy) / (distance if distance > 0.01 else 0.01)
                reach = toward * coast + accelerate
                if reach > cap:
                    reach = cap
                if reach <= 0.0:
                    reach = 0.0
                margin = distance - radius - reach
                if margin < room:
                    room = margin
                    if room < reject_below:
                        return room
        return room

    def _shot_arrival_tick(self, tx, ty, speed=30.0):
        bx, by, bvx, bvy = self._B
        dx = tx - bx
        dy = ty - by
        distance = sqrt(dx * dx + dy * dy)
        if distance < 0.05:
            return 0
        ux = dx / distance
        uy = dy / distance
        along = bvx * ux + bvy * uy
        sideways = _v7_bound_b1 if 0.0 < (_v7_bound_b1 := (bvx * bvx + bvy * bvy - along * along)) else 0.0
        attainable = along + sqrt(_v7_bound_b2 if 0.0 < (_v7_bound_b2 := (self.KI2 - sideways)) else 0.0)
        launch = _v7_bound_b3 if 0.1 < (_v7_bound_b3 := min(speed, attainable, 30.0)) else 0.1
        bp = self.BP
        if launch * bp[60] < distance:
            return 61
        lo = _bisect_left(bp, distance / launch, 1, 60)
        while lo > 1 and launch * bp[lo - 1] >= distance:
            lo -= 1
        while lo < 60 and launch * bp[lo] < distance:
            lo += 1
        return lo

    def _arrival(self, pl, tx, ty, cutoff=60):
        cutoff = int(cutoff)
        if not 60 > cutoff:
            cutoff = 60
        if not 1 < cutoff:
            cutoff = 1
        px, py, pvx, pvy = pl
        dx = tx - px
        dy = ty - py
        distance = sqrt(dx * dx + dy * dy)
        radius = self.RAD
        if distance <= radius:
            return 0
        toward = pvx * (dx / distance) + pvy * (dy / distance)
        if not 0.0 < toward:
            toward = 0.0
        pc = self.PC
        acc_pa = self._AP
        cap = self._RUN_CAP
        t = toward * pc[cutoff] + acc_pa[cutoff]
        if not distance <= (cap[cutoff] if t > cap[cutoff] else t) + radius:
            return cutoff + 1
        lo = _bisect_left(self._CAPR, distance, 1, cutoff)
        hi = cutoff
        while lo < hi:
            mid = (lo + hi) // 2
            t = toward * pc[mid] + acc_pa[mid]
            if distance <= (cap[mid] if t > cap[mid] else t) + radius:
                hi = mid
            else:
                lo = mid + 1
        return lo

    def _runners(self):
        mp = self._MP
        MD = self._MD
        receiver = self._receiver
        lt = self._LT
        if self._tick - self._pass_tick > 25 or (lt is not None and lt >= len(mp)):
            receiver = None
        keyed = []
        for i in range(1, len(mp)):
            px, py, pvx, pvy = mp[i]
            d = MD[i]
            keyed.append((d - (0.3 if i == receiver else 0), i, (i, px, py, pvx, pvy, d)))
        keyed.sort()
        return [r for _, _, r in keyed]

    def race(self):
        bx, by, vx0, vy0 = self._B
        d60 = self.BP[60]
        ex = bx + vx0 * d60
        ey = by + vy0 * d60
        if abs(ex) >= self.WALLX or abs(ey) >= self.WALLY:
            return self._wall_race()
        speed = self.MS
        accel = self.ACC
        radius = self.RAD
        runners = self._runners()
        if runners[0][5] <= radius:
            self._race_arrival_tick = 1
            return (runners[0][0], (bx + vx0 * 0.15, by + vy0 * 0.15))
        RT = self._RACE_TIMES
        GR = self._RACE_G
        sp0 = sqrt(vx0 * vx0 + vy0 * vy0)
        need = min([r[5] for r in runners]) - radius - 1e-06
        lo = 0
        while lo < 20 and sp0 * GR[lo][0] + GR[lo][1] < need:
            lo += 1
        for i, distance, t, mm in RT[lo:] if lo else RT:
            x = bx + vx0 * distance
            y = by + vy0 * distance
            for r in runners:
                dx = x - r[1]
                dy = y - r[2]
                squared = dx * dx + dy * dy
                if squared > mm:
                    continue
                d = sqrt(squared)
                toward = (dx * r[3] + dy * r[4]) / (d if 0.01 < d else 0.01)
                delay = (speed - toward) / accel * 0.5 if speed > toward else 0.0
                td = t - delay
                reach = speed * (td if 0.0 < td else 0.0) + radius
                if d <= reach:
                    decay = self.BD[i]
                    self._race_arrival_tick = i
                    return (r[0], (x + vx0 * decay * 0.1, y + vy0 * decay * 0.1))
        x = ex
        y = ey
        t = 60 * self.DT
        chosen = min(runners, key=lambda r: (_h if t < (_h := (sqrt((x - r[1]) * (x - r[1]) + (y - r[2]) * (y - r[2])) / speed)) else t, r[5]))
        self._race_arrival_tick = 3
        return (chosen[0], (x, y))

    def _wall_race(self):
        speed = self.MS
        accel = self.ACC
        radius = self.RAD
        bx, by, bvx, bvy = self._B
        runners = self._runners()
        if runners[0][5] <= radius:
            self._race_arrival_tick = 1
            return (runners[0][0], (bx + bvx * 0.15, by + bvy * 0.15))
        dt = self.DT
        drag = self.DRAG
        factor = dt * (1 + drag + drag * drag)
        decay = drag ** 3
        x, y = (bx, by)
        vx, vy = (bvx, bvy)
        wallx, wally = (self.WALLX, self.WALLY)
        mouth = self.GW / 2
        last = (0.0, x, y)
        for i in range(3, 61, 3):
            nx = x + vx * factor
            ny = y + vy * factor
            if abs(nx) <= wallx and abs(ny) <= wally:
                x, y = (nx, ny)
                vx *= decay
                vy *= decay
            else:
                goal = False
                for _ in range(3):
                    x += vx * dt
                    y += vy * dt
                    if abs(y) > wally:
                        y = _v7_clip_lo1 if (_v7_clip_x1 := y) < (_v7_clip_lo1 := (-wally)) else _v7_clip_hi1 if _v7_clip_x1 > (_v7_clip_hi1 := wally) else _v7_clip_x1
                        vy *= -0.75
                    if abs(x) > wallx:
                        if abs(y) < mouth:
                            goal = True
                            break
                        x = _v7_clip_lo2 if (_v7_clip_x2 := x) < (_v7_clip_lo2 := (-wallx)) else _v7_clip_hi2 if _v7_clip_x2 > (_v7_clip_hi2 := wallx) else _v7_clip_x2
                        vx *= -0.75
                    vx *= drag
                    vy *= drag
                if goal:
                    break
            t = i * dt
            last = (t, x, y)
            maximum = speed * t + radius
            mm = maximum * maximum
            for r in runners:
                dx = x - r[1]
                dy = y - r[2]
                squared = dx * dx + dy * dy
                if squared > mm:
                    continue
                d = sqrt(squared)
                toward = (dx * r[3] + dy * r[4]) / (d if d > 0.01 else 0.01)
                delay = (speed - toward) / accel * 0.5 if speed > toward else 0.0
                reach = speed * (t - delay if t > delay else 0.0) + radius
                if d <= reach:
                    self._race_arrival_tick = i
                    return (r[0], (x + vx * 0.1, y + vy * 0.1))
        t, x, y = last
        chosen = min(runners, key=lambda r: (_v7_bound_b3 if (_v7_bound_a3 := t) < (_v7_bound_b3 := (sqrt((x - r[1]) * (x - r[1]) + (y - r[2]) * (y - r[2])) / speed)) else _v7_bound_a3, r[5]))
        self._race_arrival_tick = 3
        return (chosen[0], (x, y))

    def _finish_margin_target(self, cands, quality):
        gx = self.OPG
        op = self._OP
        keeper = None
        kd = None
        for q in op:
            d = sqrt((q[0] - gx) * (q[0] - gx) + q[1] * q[1])
            if keeper is None or d < kd:
                keeper = q
                kd = d
        if keeper is None:
            return max(cands, key=_key1)[0]
        ranked = sorted((c for c in cands if c[1] >= quality - 0.28), key=_key1, reverse=True)[:3]
        if not ranked:
            ranked = [max(cands, key=_key1)]
        best_target = ranked[0][0]
        best_score = -1e+100
        for c in ranked:
            target = c[0]
            ball_tick = self._shot_arrival_tick(target[0], target[1], 30.0)
            keeper_tick = self._arrival(keeper, target[0], target[1], _v7_bound_b1 if 60 > (_v7_bound_b1 := (ball_tick + 12)) else 60)
            margin = keeper_tick - ball_tick
            lateral_gap = abs(target[1] - keeper[1])
            score = c[1] + 0.085 * (_v7_clip_lo2 if (_v7_clip_x2 := margin) < (_v7_clip_lo2 := (-8.0)) else 12.0 if _v7_clip_x2 > 12.0 else _v7_clip_x2) + 0.018 * (12.0 if (_v7_bound_a3 := lateral_gap) > 12.0 else _v7_bound_a3)
            if score > best_score:
                best_score = score
                best_target = target
        return best_target

    def _opening(self, ox, oy, lead_op):
        gx = self.OPG
        _v7_GW = self.GW
        mouth = _v7_GW / 2 - self.BR - 0.3
        best = -100.0
        end_x = gx + 0.5
        targets = [-mouth, 0.0, mouth]
        _v7_WALLX = self.WALLX
        if ox < _v7_WALLX - 0.1:
            post = _v7_GW * 0.5 - 0.15
            scale = (end_x - ox) / (_v7_WALLX - ox)
            lo = _v7_bound_b1 if (_v7_bound_a1 := (-post)) < (_v7_bound_b1 := (oy + (-post - oy) * scale)) else _v7_bound_a1
            hi = _v7_bound_b2 if (_v7_bound_a2 := post) > (_v7_bound_b2 := (oy + (post - oy) * scale)) else _v7_bound_a2
            if lo < hi:
                targets.extend((lo, hi))
        for gy in targets:
            dx = end_x - ox
            if dx <= 0.01:
                continue
            if ox < _v7_WALLX and abs(oy + (gy - oy) * (_v7_WALLX - ox) / dx) >= _v7_GW * 0.5:
                continue
            length = sqrt(dx * dx + (gy - oy) * (gy - oy))
            ux, uy = (dx / length, (gy - oy) / length)
            room = 5.0
            for x, y in lead_op:
                along = (x - ox) * ux + (y - oy) * uy
                if along < 0 or along > length + 1:
                    continue
                across = abs((x - ox) * uy - (y - oy) * ux)
                room = _v7_bound_b4 if (_v7_bound_a4 := room) > (_v7_bound_b4 := (across - 1.45 - 3.5 * (_v7_bound_b3 if 0.0 < (_v7_bound_b3 := (along / 22.0 - 0.2)) else 0.0))) else _v7_bound_a4
            best = _v7_bound_b5 if (_v7_bound_a5 := best) < (_v7_bound_b5 := room) else _v7_bound_a5
            if best >= 4.0:
                return 4.0
        return _v7_clip_lo6 if (_v7_clip_x6 := best) < (_v7_clip_lo6 := (-4.0)) else 4.0 if _v7_clip_x6 > 4.0 else _v7_clip_x6

    def _best_pass(self, i, pressure, floor=-1e+100):
        bx, by, bvx, bvy = self._B
        op = self._OP
        mp = self._MP
        W = self.W
        H = self.H
        gx = self.OPG
        xmin = -W / 2 + 2
        xmax = gx - 3
        ymin = -H / 2 + 2
        ymax = H / 2 - 2
        cbonus = H + 12.0
        base = []
        for j in range(1, len(mp)):
            if j == i:
                continue
            x, y, qvx, qvy = mp[j]
            d = sqrt((x - bx) * (x - bx) + (y - by) * (y - by))
            cutback = bx > gx - 22 and x > bx - 12 and (abs(y) < abs(by) - 3)
            recycle = pressure < 4.0 and x >= bx - 3.5
            if x < bx + 2 and (not cutback) and (not recycle) or d > 32 or d < 5:
                continue
            t = d / 15.0
            target = (_v7_clip_lo1 if (_v7_clip_x1 := (x + qvx * t * 0.5)) < (_v7_clip_lo1 := xmin) else _v7_clip_hi1 if _v7_clip_x1 > (_v7_clip_hi1 := xmax) else _v7_clip_x1, _v7_clip_lo2 if (_v7_clip_x2 := (y + qvy * t * 0.5)) < (_v7_clip_lo2 := ymin) else _v7_clip_hi2 if _v7_clip_x2 > (_v7_clip_hi2 := ymax) else _v7_clip_x2)
            upper = target[0] - bx + 10.0 - 0.25 * d + (cbonus if cutback else 0.0)
            base.append((upper, j, target, d, cutback))
        cands = list(base)
        for c in base:
            j = c[1]
            qx, qy = (mp[j][0], mp[j][1])
            ctx, cty = c[2]
            for fraction in (0.0, 0.5):
                tx = qx + fraction * (ctx - qx)
                ty = qy + fraction * (cty - qy)
                target = (_v7_clip_lo3 if (_v7_clip_x3 := tx) < (_v7_clip_lo3 := xmin) else _v7_clip_hi3 if _v7_clip_x3 > (_v7_clip_hi3 := xmax) else _v7_clip_x3, _v7_clip_lo4 if (_v7_clip_x4 := ty) < (_v7_clip_lo4 := ymin) else _v7_clip_hi4 if _v7_clip_x4 > (_v7_clip_hi4 := ymax) else _v7_clip_x4)
                if sqrt((target[0] - ctx) * (target[0] - ctx) + (target[1] - cty) * (target[1] - cty)) < 0.5:
                    continue
                upper = target[0] - bx + 10.0 - 0.25 * c[3] + (cbonus if c[4] else 0.0)
                cands.append((upper, j, target, c[3], c[4]))
        cands.sort(key=_key0, reverse=True)
        best_pass = None
        value = -1e+100
        pspeed = 29.5
        proom = 1.0
        aby = abs(by)
        pass_movement = self.move(i, bx + 3.0, by)
        for c in cands:
            tx, ty = c[2]
            aty = abs(ty)
            ub = tx - bx + 10.0 - 0.25 * c[3]
            if c[4]:
                cb_ = (aby - aty) * 2.0 + 12.0
                if cb_ > 0:
                    ub += cb_
            if tx > 12:
                ub += (_v7_bound_b5 if 8.0 > (_v7_bound_b5 := ((tx - 12) * 0.24)) else 8.0) + 0.3 * (_v7_bound_b6 if 0.0 < (_v7_bound_b6 := (10.0 - aty)) else 0.0)
            if ub + 1e-09 <= value or ub + 1e-09 <= floor:
                continue
            wx, wy = self._launch(tx, ty, pspeed)
            if self._self_blocks(i, wx, wy, pass_movement[0], pass_movement[1]):
                continue
            room = self.lane(tx, ty, 25.0, cap=5.0, reject_below=proom)
            if room <= proom:
                continue
            ball_tick = self._shot_arrival_tick(tx, ty, pspeed)
            if ball_tick > 60:
                continue
            if self._arrival(mp[c[1]], tx, ty, ball_tick) > ball_tick:
                continue
            lim = ball_tick + 2
            cut = _v7_bound_b7 if 60 > (_v7_bound_b7 := lim) else 60
            blocked = False
            for q in op:
                if self._arrival(q, tx, ty, cut) <= lim:
                    blocked = True
                    break
            if blocked:
                continue
            space = min([sqrt((q[0] - tx) * (q[0] - tx) + (q[1] - ty) * (q[1] - ty)) for q in op])
            score = tx - bx + (5 if (_v7_bound_a8 := room) > 5 else _v7_bound_a8) * 2 - 0.25 * c[3]
            if c[4] and space > 3.5:
                score += (abs(by) - abs(ty)) * 2.0 + 12.0
            if tx > 12 and space > 4.5:
                score += (_v7_bound_b9 if 8.0 > (_v7_bound_b9 := ((tx - 12) * 0.24)) else 8.0) * (_v7_bound_b10 if 1.0 > (_v7_bound_b10 := (room / 3.0)) else 1.0)
                score += 0.3 * (_v7_bound_b11 if 0.0 < (_v7_bound_b11 := (10.0 - abs(ty))) else 0.0)
            if score > value:
                value = score
                best_pass = c
                if self._efficient_attack and tx > bx + 4.0 and (score > 0.0) and (pressure < 7.0 or score > 22.0):
                    return (best_pass, value)
        return (best_pass, value)

    def _pm_eval(self, j, tx, ty, kicker=None, movement=None):
        bx, by, bvx, bvy = self._B
        dx = tx - bx
        dy = ty - by
        L = sqrt(dx * dx + dy * dy)
        if L < 4.0 or L > 42.0:
            return None
        ux = dx / L
        uy = dy / L
        along = bvx * ux + bvy * uy
        side = bvx * bvx + bvy * bvy - along * along
        KI2 = self.KI2
        if side > KI2 + 1e-06:
            return None
        spare = KI2 - side
        s = along + sqrt(spare if 0.0 < spare else 0.0)
        if not 30.0 > s:
            s = 30.0
        if s < 6.0:
            return None
        bp = self.BP
        if s * bp[60] < L:
            return None
        lo = _bisect_left(bp, L / s, 1, 60)
        while lo > 1 and s * bp[lo - 1] >= L:
            lo -= 1
        while lo < 60 and s * bp[lo] < L:
            lo += 1
        karr = lo
        rq = self._MP[j]
        if karr < 60:
            ex = tx - rq[0]
            ey = ty - rq[1]
            lim = self._CAPR[karr + 1]
            if ex * ex + ey * ey > lim * lim * 1.0000001:
                return None
        if kicker is not None and self._self_blocks(kicker, *self._launch(tx, ty, 30.0), movement[0], movement[1]):
            return None
        rk = self._arrival(rq, tx, ty, karr + 1 if 60 > karr + 1 else 60)
        if rk > karr + 1:
            return None
        ms = self.MS
        hzf = self.HZF
        R = 2.2
        margin = 4.0 if rk + 4 < 61 and (rk + 4 - karr) * ms / hzf + self.RAD - R < 4.0 - 1e-08 else 99.0
        steps = None
        reach_all = ms * karr / hzf
        dk_cut = rk + 4 if 60 > rk + 4 else 60
        dk_lim = rk + 4
        capr_cut = self._CAPR[dk_cut]
        capr_cut = capr_cut * capr_cut * 1.0000001
        for q in self._OP:
            qx, qy, qvx, qvy = q
            rx = qx - bx
            ry = qy - by
            a = rx * ux + ry * uy
            a = 0.0 if a < 0.0 else L if a > L else a
            ex = rx - a * ux
            ey = ry - a * uy
            lim = margin + R + reach_all
            if lim > 0.0 and ex * ex + ey * ey > lim * lim * 1.0000001:
                continue
            if sqrt(ex * ex + ey * ey) - R - reach_all > margin:
                continue
            ex = tx - qx
            ey = ty - qy
            if dk_lim > 60 or ex * ex + ey * ey <= capr_cut:
                if self._arrival(q, tx, ty, dk_cut) <= dk_lim:
                    return None
            if steps is None:
                steps = [(bx + ux * (s * ball_part), by + uy * (s * ball_part), coast, accelerate, cap) for k, ball_part, coast, accelerate, cap in self._PASS_STEPS[karr]]
            for px, py, coast, accelerate, cap in steps:
                ex = px - qx
                ey = py - qy
                lim = (margin if margin > 0.4 else 0.4) + R + cap
                if ex * ex + ey * ey > lim * lim * 1.0000001:
                    continue
                d = sqrt(ex * ex + ey * ey)
                low = d - R - cap
                if low >= margin and low >= 0.4:
                    continue
                if d > 1e-06:
                    toward = (ex * qvx + ey * qvy) / d
                else:
                    toward = 0.0
                reach = toward * coast + accelerate
                if reach > cap:
                    reach = cap
                m = d - R - reach
                if m < 0.4:
                    return None
                if m < margin:
                    margin = m
        return (margin, karr, rk)

    def _pm_pass(self, i, pressure, floor=-1e+100):
        bx, by, bvx, bvy = self._B
        mp = self._MP
        op = self._OP
        gx = self.OPG
        dt = self.DT
        best = None
        bestv = -1000000000.0
        best_order = 1000000000
        opening_op = [(q[0] + q[2] * 0.25, q[1] + q[3] * 0.25) for q in op] if bx > 15.0 else None
        current_opening = self._opening(bx, by, opening_op) if opening_op else 0.0
        pass_movement = self.move(i, bx + 3.0, by)
        candidates = []
        order = 0
        for j in range(1, len(mp)):
            if j == i:
                continue
            qx, qy, qvx, qvy = mp[j]
            cands = []
            tx, ty = (qx, qy)
            for _ in range(2):
                k = self._shot_arrival_tick(tx, ty, 30.0)
                if k > 60:
                    break
                t = k * dt * 1.0
                tx = qx + qvx * t
                ty = qy + qvy * t
            cands.append((tx, ty))
            sp = 9.0
            cands.append((qx + sp, qy))
            cands.append((qx + sp * 0.7, qy + sp * 0.7))
            cands.append((qx + sp * 0.7, qy - sp * 0.7))
            sp2 = 13.0
            cands.append((qx + sp2, qy))
            cands.append((qx + sp2 * 0.7, qy + sp2 * 0.7))
            cands.append((qx + sp2 * 0.7, qy - sp2 * 0.7))
            for tx, ty in cands:
                original_order = order
                order += 1
                if abs(ty) > 28.0 or tx > gx - 2.0 or tx < -46.0:
                    continue
                prog = tx - bx
                if prog < -15.0:
                    continue
                upper = (prog if prog > 0 else prog * 1.5) + 8.0
                if tx > 20.0:
                    height = 12.0 - abs(ty)
                    upper += (tx - 20.0) * 0.4 + (height if height > 0.0 else 0.0) * 0.3
                if opening_op:
                    upper += 3.0 * (4.0 - current_opening)
                candidates.append((upper, original_order, j, tx, ty, prog))
        candidates.sort(key=_key0, reverse=True)
        for upper, original_order, j, tx, ty, prog in candidates:
            if upper + 1e-09 < bestv or upper + 1e-09 <= floor:
                break
            r = self._pm_eval(j, tx, ty, i, pass_movement)
            if r is None:
                continue
            margin, karr, rk = r
            if margin < 0.4:
                continue
            space = 1000000000.0
            for q in op:
                s_ = sqrt((q[0] - tx) * (q[0] - tx) + (q[1] - ty) * (q[1] - ty))
                if s_ < space:
                    space = s_
            v = (prog if prog > 0 else prog * 1.5) + (margin if margin < 4.0 else 4.0) * 1.0 + (space if space < 10.0 else 10.0) * 0.4
            if tx > 20.0:
                height = 12.0 - abs(ty)
                v += (tx - 20.0) * 0.4 + (height if height > 0.0 else 0.0) * 0.3
            if opening_op:
                if v + 3.0 * (4.0 - current_opening) < bestv - 1e-09:
                    continue
                v += 3.0 * (self._opening(tx, ty, opening_op) - current_opening)
            if v > bestv or (v == bestv and original_order < best_order):
                bestv = v
                best_order = original_order
                best = (j, (tx, ty))
        return (best, bestv)

    def _launch(self, tx, ty, speed):
        bx, by, vx, vy = self._B
        ux = tx - bx
        uy = ty - by
        d = sqrt(ux * ux + uy * uy)
        if d > 1e-09:
            ux = ux / d
            uy = uy / d
        else:
            ux = 0.0
            uy = 0.0
        impulse = self.KI
        parallel = vx * ux + vy * uy
        sideways = vx * vx + vy * vy - parallel * parallel
        spare = impulse * impulse - sideways
        available = parallel + sqrt(spare if 0.0 < spare else 0.0)
        cap = available if 0.1 < available else 0.1
        if speed > cap:
            speed = cap
        kx = ux * speed - vx
        ky = uy * speed - vy
        h = sqrt(kx * kx + ky * ky)
        power = h / impulse
        if not 1.0 > power:
            power = 1.0
        if h > 1e-09:
            dx = kx / h
            dy = ky / h
        else:
            dx = 0.0
            dy = 0.0
        n = sqrt(dx * dx + dy * dy)
        if n > 1e-09:
            dx = dx / n
            dy = dy / n
        else:
            dx = 0.0
            dy = 0.0
        wx = vx + dx * power * impulse
        wy = vy + dy * power * impulse
        s = sqrt(wx * wx + wy * wy)
        if s > 30.0:
            wx *= 30.0 / s
            wy *= 30.0 / s
        return (wx, wy)

    def _self_blocks_kick(self, i, action, launch=None):
        vx, vy = self._launch_velocity(action) if launch is None else launch
        mx, my = action.get('movement', (0.0, 0.0))
        return self._self_blocks(i, vx, vy, mx, my)

    def _self_blocks(self, i, vx, vy, mx, my):
        B = self._B
        bx = B[0]
        by = B[1]
        key = (i, mx, my)
        steps = self._kick_body_cache.get(key)
        dt = self.DT
        if steps is None:
            H = self.H
            PR = self.PR
            ms = self.MS
            px, py, pvx, pvy = self._MP[i]
            acc = self.ACC
            xmin, xmax = (self.MYG + PR, self.OPG - PR)
            ymin, ymax = (-H * 0.5 + PR, H * 0.5 - PR)
            steps = []
            for _ in range(3):
                pvx = pvx * 0.9 + mx * acc * dt
                pvy = pvy * 0.9 + my * acc * dt
                speed = sqrt(pvx * pvx + pvy * pvy)
                if speed > ms:
                    pvx *= ms / speed
                    pvy *= ms / speed
                px = clip(px + pvx * dt, xmin, xmax)
                py = clip(py + pvy * dt, ymin, ymax)
                steps.append((px, py, pvx, pvy))
            self._kick_body_cache[key] = steps
        drag = self.DRAG
        radius = self.PR + self.BR
        radius2 = radius * radius * 1.0000001
        for px, py, pvx, pvy in steps:
            bx += vx * dt
            by += vy * dt
            dx = bx - px
            dy = by - py
            if dx * dx + dy * dy >= radius2:
                vx *= drag
                vy *= drag
                continue
            distance = sqrt(dx * dx + dy * dy)
            if distance < radius and distance > 1e-06:
                if ((vx - pvx) * dx + (vy - pvy) * dy) / distance < -0.5:
                    return True
            vx *= drag
            vy *= drag
        return False

    def _carry_flight(self, i, action, velocities=None, launch=None):
        B = self._B
        bx = B[0]
        by = B[1]
        vx, vy = self._launch_velocity(action) if launch is None else launch
        px, py, pvx, pvy = self._MP[i]
        mx, my = action.get('movement', (0.0, 0.0))
        PR = self.PR
        radius = PR + self.BR
        deflected = False
        ACC = self.ACC
        DRAG = self.DRAG
        DT = self.DT
        MS = self.MS
        WALLX = self.WALLX
        WALLY = self.WALLY
        H = self.H
        xlo = self.MYG + PR
        xhi = self.OPG - PR
        ylo = -H * 0.5 + PR
        yhi = H * 0.5 - PR
        mouth = self.GW * 0.5
        radius2 = radius * radius * 1.0000001
        for step in range(5):
            if velocities is None:
                pvx = pvx * 0.9 + mx * ACC * DT
                pvy = pvy * 0.9 + my * ACC * DT
                speed = sqrt(pvx * pvx + pvy * pvy)
                if speed > MS:
                    pvx *= MS / speed
                    pvy *= MS / speed
            else:
                pvx, pvy = velocities[step]
            px = px + pvx * DT
            px = xlo if px < xlo else xhi if px > xhi else px
            py = py + pvy * DT
            py = ylo if py < ylo else yhi if py > yhi else py
            bx += vx * DT
            by += vy * DT
            dx = bx - px
            dy = by - py
            if dx * dx + dy * dy < radius2 and 1e-06 < (distance := sqrt(dx * dx + dy * dy)) < radius:
                nx = dx / distance
                ny = dy / distance
                closing = (vx - pvx) * nx + (vy - pvy) * ny
                bx = px + nx * radius
                by = py + ny * radius
                if closing < 0.0:
                    if closing < -0.5:
                        deflected = True
                    vx -= 1.25 * closing * nx
                    vy -= 1.25 * closing * ny
            if abs(by) > WALLY:
                by = -WALLY if by < -WALLY else WALLY if by > WALLY else by
                vy *= -0.75
            if abs(bx) > WALLX and abs(by) > mouth:
                bx = -WALLX if bx < -WALLX else WALLX if bx > WALLX else bx
                vx *= -0.75
            vx *= DRAG
            vy *= DRAG
        return (bx, by) if deflected else None

    def _goal_line_wall(self):
        return sum((q[0] > self.OPG - 5.0 and abs(q[1]) < self.GW * 0.5 + 2.0 and (sqrt(q[2] * q[2] + q[3] * q[3]) < 1.0) for q in self._OP)) >= 4

    def _scores_in_free_flight(self, action, launch=None):
        bx, by = self._B[:2]
        vx, vy = self._launch_velocity(action) if launch is None else launch
        if vx <= 0.01:
            return False
        _v7_DRAG = self.DRAG
        _v7_DT = self.DT
        _v7_GW = self.GW
        for plane in (self.WALLX, self.OPG):
            distance = _v7_bound_b1 if 0.0 < (_v7_bound_b1 := (plane - bx)) else 0.0
            remaining = 1.0 - distance * (1.0 - _v7_DRAG) / (vx * _v7_DT)
            if remaining <= 0.0:
                return False
            if abs(by + vy * distance / vx) >= _v7_GW * 0.5:
                return False
            k = _v7_bound_b3 if 1 < (_v7_bound_b3 := ceil(log(_v7_bound_b2 if 1e-15 < (_v7_bound_b2 := remaining) else 1e-15) / log(_v7_DRAG))) else 1
            y = by + vy * _v7_DT * (1.0 - _v7_DRAG ** k) / (1.0 - _v7_DRAG)
            if abs(y) >= _v7_GW * 0.5:
                return False
        return True

    def on_ball(self, i, leading):
        bx, by, bvx, bvy = self._B
        op = self._OP
        mp = self._MP
        W = self.W
        H = self.H
        gx = self.OPG
        gap = sqrt((gx - bx) * (gx - bx) + by * by)
        goal_wall = bx > 12.0 and self._goal_line_wall()
        packed = 0
        for q in op:
            if q[0] > bx - 2.0 and abs(q[1] - by * 0.5) < 14.0:
                packed += 1
        self._packed = packed
        if packed >= 4 and bx > 0.0:
            leading = True
        _v7_GW = self.GW
        _v7_WALLX = self.WALLX
        if gx - bx < 48 and (not self._cycle_hold_shot):
            mouth = _v7_GW / 2 - self.BR - 0.3
            sreach = 0.0 if goal_wall else 4.5 if leading else 6.0
            cands = []
            quality = -1e+100
            best = None
            targets = [mouth * frac for frac in ((-1.0, 0.0, 1.0) if self._efficient_attack else (-1.0, -0.67, -0.33, 0.0, 0.33, 0.67, 1.0))]
            if bx < _v7_WALLX - 0.1:
                post = _v7_GW * 0.5 - 0.15
                scale = (gx + 0.5 - bx) / (_v7_WALLX - bx)
                lo = _v7_bound_b1 if (_v7_bound_a1 := (-post)) < (_v7_bound_b1 := (by + (-post - by) * scale)) else _v7_bound_a1
                hi = _v7_bound_b2 if (_v7_bound_a2 := post) > (_v7_bound_b2 := (by + (post - by) * scale)) else _v7_bound_a2
                if lo < hi:
                    targets.extend((lo, hi))
            if goal_wall:
                defenders = sorted((q for q in op if q[0] > gx - 5.0), key=_key1)
                for a, b in zip(defenders, defenders[1:]):
                    line_x = (a[0] + b[0]) * 0.5
                    gap_y = (a[1] + b[1]) * 0.5
                    gy = by + (gap_y - by) * (gx + 0.5 - bx) / (_v7_bound_b3 if 0.5 < (_v7_bound_b3 := (line_x - bx)) else 0.5)
                    targets.append(_v7_clip_lo4 if (_v7_clip_x4 := gy) < (_v7_clip_lo4 := (-mouth)) else _v7_clip_hi4 if _v7_clip_x4 > (_v7_clip_hi4 := mouth) else _v7_clip_x4)
            if leading:
                shot_bar = X_CLOSE_P if gap < 13 else 0.1
            else:
                sdx = gx - bx
                shot_bar = X_CLOSE if gap < 11.5 else X_SADD + (0.0 if sdx < 18.0 else 0.65 if sdx < 27.0 else 1.25 if sdx < 36.0 else 1.85)
            for gy in targets:
                tgt = (gx + 0.5, gy)
                launch = self._launch(tgt[0], tgt[1], 30.0)
                if self._self_blocks(i, launch[0], launch[1], 0.0, 0.0) or not self._scores_in_free_flight(None, launch):
                    continue
                room = self._flight_shot_room(tgt[0], tgt[1], 30.0, sreach, launch, (quality if quality > shot_bar else shot_bar) - 0.28 - 1e-09) if sreach > 0.0 else self.lane(tgt[0], tgt[1], 30.0, sreach)
                if self._efficient_attack and room > 2.0:
                    return self.strike(tgt[0], tgt[1], 30.0)
                cands.append((tgt, room))
                if room > quality:
                    quality = room
                    best = tgt
            if leading:
                if best is not None and (quality > 0.1 or (gap < 13 and quality > X_CLOSE_P)):
                    if gap < 10.0 and quality > 1.5:
                        finish = best
                    else:
                        finish = self._finish_margin_target(cands, quality)
                    if finish is None:
                        finish = best
                    return self.strike(finish[0], finish[1], 30.0, (0.0, 0.0))
            else:
                dx = gx - bx
                if gap < 11.5:
                    required = X_CLOSE
                elif dx < 18.0:
                    required = 0.0
                elif dx < 27.0:
                    required = 0.65
                elif dx < 36.0:
                    required = 1.25
                else:
                    required = 1.85
                if best is not None and quality > required + (X_SADD if gap >= 11.5 else 0.0):
                    st = self._finish_margin_target(cands, quality)
                    if st is None:
                        st = best
                    return self.strike(st[0], st[1], 30.0, (0.0, 0.0))
        pressure = self._near_opp
        use_pm = not self._efficient_attack
        _v7_PM_TH = 1.0
        th = _v7_PM_TH
        if use_pm:
            pm, pv = self._pm_pass(i, pressure, -3.0 if pressure < 3.0 else th)
            if pm is not None and (not goal_wall or pressure < 3.0 or pm[1][0] > bx + 4.0) and (pv > th or (pressure < 3.0 and pv > -3.0 and (th == _v7_PM_TH))):
                self._receiver = pm[0]
                self._pass_tick = self._tick
                return self.strike(pm[1][0], pm[1][1], 30.0, self.move(i, bx + 3, by))
        best_pass, value = self._best_pass(i, pressure, 0.0 if pressure < 7.0 else 22.0)
        pspeed = 29.5
        if best_pass is not None and (not goal_wall or pressure < 3.0 or best_pass[2][0] > bx + 4.0) and (value > 0.0) and (pressure < 7.0 or value > 22.0):
            self._receiver = best_pass[1]
            self._pass_tick = self._tick
            tx, ty = best_pass[2]
            return self.strike(tx, ty, pspeed, self.move(i, bx + 3, by))
        angle = atan2(-by, gx - bx)
        dt = self.DT
        drag = self.DRAG
        travel = dt * (1 + drag + drag ** 2 + drag ** 3 + drag ** 4)
        acceleration = self.ACC
        max_speed = self.MS
        kick_impulse = self.KI
        kick_range = self.KR
        p0x, p0y, p0vx, p0vy = mp[i]
        hlim = H / 2 - 2
        carries = []
        escaping = pressure < 7.0 and bx < gx - 3.0
        _v7_CARRY_SET = (0.0, -0.5, 0.5, -1.0, 1.0, -1.5, 1.5)
        cf_PR = self.PR
        cf_r = cf_PR + self.BR
        cf_r2 = cf_r * cf_r * 1.0000001
        cf_xlo = self.MYG + cf_PR
        cf_xhi = self.OPG - cf_PR
        cf_ylo = -H * 0.5 + cf_PR
        cf_yhi = H * 0.5 - cf_PR
        cf_wx = self.WALLX
        cf_wy = self.WALLY
        cf_mouth = self.GW * 0.5
        offsets = (0.0, -0.5, 0.5) if self._efficient_attack else _v7_CARRY_SET + (-2.1, 2.1, -2.7, 2.7) if escaping else _v7_CARRY_SET
        for offset in offsets:
            a = angle + offset
            ux = cos(a)
            uy = sin(a)
            dx_ = bx + ux * 5
            dy_ = by + uy * 5
            if abs(dy_) > hlim or dx_ > gx - 1:
                continue
            movement = self.move(i, dx_, dy_)
            px, py, vx, vy = (p0x, p0y, p0vx, p0vy)
            m0 = movement[0] * acceleration * dt
            m1 = movement[1] * acceleration * dt
            carry_velocities = []
            for _ in range(5):
                vx = vx * 0.9 + m0
                vy = vy * 0.9 + m1
                v = sqrt(vx * vx + vy * vy)
                if v > max_speed:
                    vx *= max_speed / v
                    vy *= max_speed / v
                carry_velocities.append((vx, vy))
                px += vx * dt
                py += vy * dt
            tx = px + ux * 1.25
            ty = py + uy * 1.25
            speed = 3.5 if (_v7_clip_x5 := (sqrt((tx - bx) * (tx - bx) + (ty - by) * (ty - by)) / travel)) < 3.5 else 11.0 if _v7_clip_x5 > 11.0 else _v7_clip_x5
            sdx = tx - bx
            sdy = ty - by
            sd = sqrt(sdx * sdx + sdy * sdy)
            if sd > 1e-09:
                sux = sdx / sd
                suy = sdy / sd
            else:
                sux = 0.0
                suy = 0.0
            parallel = bvx * sux + bvy * suy
            spare = kick_impulse * kick_impulse - (bvx * bvx + bvy * bvy - parallel * parallel)
            available = parallel + sqrt(spare if 0.0 < spare else 0.0)
            if not 0.1 < available:
                available = 0.1
            if speed > available:
                speed = available
            kx = sux * speed - bvx
            ky = suy * speed - bvy
            kh = sqrt(kx * kx + ky * ky)
            kp = kh / kick_impulse
            if not 1.0 > kp:
                kp = 1.0
            if kh > 1e-09:
                kx = kx / kh
                ky = ky / kh
            else:
                kx = 0.0
                ky = 0.0
            action = {'movement': movement, 'kick_direction': (kx, ky), 'kick_power': kp}
            vx2 = bvx + kx * kp * kick_impulse
            vy2 = bvy + ky * kp * kick_impulse
            v = sqrt(vx2 * vx2 + vy2 * vy2)
            if v > 30:
                vx2 *= 30 / v
                vy2 *= 30 / v
            pw = 0.0 if kp < 0.0 else 1.0 if kp > 1.0 else kp
            kn = sqrt(kx * kx + ky * ky)
            if kn > 1e-09:
                lx = kx / kn
                ly = ky / kn
            else:
                lx = 0.0
                ly = 0.0
            wlx = bvx + lx * pw * kick_impulse
            wly = bvy + ly * pw * kick_impulse
            wl = sqrt(wlx * wlx + wly * wly)
            if wl > 30.0:
                wlx *= 30.0 / wl
                wly *= 30.0 / wl
            launch = (wlx, wly)
            cbx = bx
            cby = by
            cvx = wlx
            cvy = wly
            cpx = p0x
            cpy = p0y
            deflected = False
            for cpvx, cpvy in carry_velocities:
                cpx = cpx + cpvx * dt
                cpx = cf_xlo if cpx < cf_xlo else cf_xhi if cpx > cf_xhi else cpx
                cpy = cpy + cpvy * dt
                cpy = cf_ylo if cpy < cf_ylo else cf_yhi if cpy > cf_yhi else cpy
                cbx += cvx * dt
                cby += cvy * dt
                cdx = cbx - cpx
                cdy = cby - cpy
                if cdx * cdx + cdy * cdy < cf_r2 and 1e-06 < (cdist := sqrt(cdx * cdx + cdy * cdy)) < cf_r:
                    cnx = cdx / cdist
                    cny = cdy / cdist
                    closing = (cvx - cpvx) * cnx + (cvy - cpvy) * cny
                    cbx = cpx + cnx * cf_r
                    cby = cpy + cny * cf_r
                    if closing < 0.0:
                        if closing < -0.5:
                            deflected = True
                        cvx -= 1.25 * closing * cnx
                        cvy -= 1.25 * closing * cny
                if abs(cby) > cf_wy:
                    cby = -cf_wy if cby < -cf_wy else cf_wy if cby > cf_wy else cby
                    cvy *= -0.75
                if abs(cbx) > cf_wx and abs(cby) > cf_mouth:
                    cbx = -cf_wx if cbx < -cf_wx else cf_wx if cbx > cf_wx else cbx
                    cvx *= -0.75
                cvx *= drag
                cvy *= drag
            endpoint = (cbx, cby) if deflected else None
            if endpoint is None:
                ex = bx + vx2 * travel
                ey = by + vy2 * travel
            else:
                ex, ey = endpoint
            forward = gap - sqrt((gx - ex) * (gx - ex) + ey * ey) if bx > gx - 22 else ex - bx
            if self._efficient_attack and forward > 0.8 and (sqrt((ex - px) * (ex - px) + (ey - py) * (ey - py)) <= kick_range - 0.1):
                wx, wy = launch
                if self._carry_contact_margin(wx, wy) > 1.5 and self.lane(ex, ey, sqrt(vx2 * vx2 + vy2 * vy2)) > 1.0:
                    if all((sqrt((q[0] - ex) * (q[0] - ex) + (q[1] - ey) * (q[1] - ey)) > 2.5 for j, q in enumerate(mp) if j != i)):
                        return action
            carries.append((forward * 1.5 + 13.5 + 4.0, action, ex, ey, px, py, forward, sqrt(vx2 * vx2 + vy2 * vy2), launch))
        carries.sort(key=_key0, reverse=True)
        best_carry = None
        best_raw = -1e+100
        opening = bx > 12 and (not leading)
        if opening:
            lead_op = [(q[0] + q[2] * 0.25, q[1] + q[3] * 0.25) for q in op]
        for c in carries:
            ex, ey = (c[2], c[3])
            if c[6] * 1.5 + 16.0 - abs(ey) * 0.025 + (4.0 if opening else 0.0) + 1e-09 <= best_raw:
                continue
            own_gap = sqrt((ex - c[4]) * (ex - c[4]) + (ey - c[5]) * (ey - c[5]))
            separation = min([sqrt((q[0] + q[2] * 0.2 - ex) * (q[0] + q[2] * 0.2 - ex) + (q[1] + q[3] * 0.2 - ey) * (q[1] + q[3] * 0.2 - ey)) for q in op])
            capped_separation = separation if separation < 5 else 5
            carry_penalty = max(0, own_gap - kick_range) * 3
            upper = c[6] * 1.5 + 6.0 + capped_separation * 2.0 - carry_penalty - abs(ey) * 0.025 + (4.0 if opening else 0.0)
            if upper + 1e-08 <= best_raw:
                continue
            other_upper = c[6] * 1.5 + capped_separation * 2.0 - carry_penalty - abs(ey) * 0.025 + (4.0 if opening else 0.0)
            reject_below = (best_raw - other_upper) / 1.5 - 1e-08
            room = self.lane(ex, ey, c[7], cap=4.0, reject_below=reject_below)
            score = c[6] * 1.5 + (4 if (_v7_bound_a6 := room) > 4 else _v7_bound_a6) * 1.5 + (5 if (_v7_bound_a7 := separation) > 5 else _v7_bound_a7) * 2.0 - (_v7_bound_b8 if 0 < (_v7_bound_b8 := (own_gap - kick_range)) else 0) * 3 - abs(ey) * 0.025
            if score + (4.0 if opening else 0.0) + 1e-07 <= best_raw:
                continue
            if pressure < 9.0:
                wx, wy = c[8]
                margin = self._carry_contact_margin(wx, wy, 1.2)
                score -= (_v7_bound_b9 if 0.0 < (_v7_bound_b9 := (1.2 - margin)) else 0.0) * 5.0
            if opening:
                if score + 4.0 + 1e-07 <= best_raw:
                    continue
                score += 1.0 * self._opening(ex, ey, lead_op)
            if score > best_raw:
                best_raw = score
                best_carry = c
        if best_carry is None:
            return self.strike(gx - 4, 0, 8.5, self.move(i, gx - 4, 0))
        return best_carry[1]

    def _keeper_reach(self, tx, ty, k):
        px, py, pvx, pvy = self._MP[0]
        dx = tx - px
        dy = ty - py
        d = sqrt(dx * dx + dy * dy)
        if d < 1e-06:
            return (1000000000.0, 0.0)
        toward = (dx * pvx + dy * pvy) / d
        k = _v7_bound_b2 if 0 < (_v7_bound_b2 := (_v7_bound_b1 if 60 > (_v7_bound_b1 := k) else 60)) else 0
        travel = toward * self.PC[k] + self.ACC * self.PA[k]
        travel = _v7_bound_b3 if (_v7_bound_a3 := travel) > (_v7_bound_b3 := (self.MS * k / self.HZF)) else _v7_bound_a3
        return (travel, d)

    def _balanced_keeper(self, original):
        B = self._B
        bx = B[0]
        by = B[1]
        KR = self.KR
        if not -43.0 < bx < -12.0 or self._near_opp > KR + 0.25:
            return original
        lim = KR + 0.25
        for q, cd in zip(self._OP, self._op_cooldowns()):
            if cd <= 1 and sqrt((q[0] - bx) * (q[0] - bx) + (q[1] - by) * (q[1] - by)) <= lim:
                break
        else:
            return original
        gx = self.MYG
        hw = self.GW * 0.5
        paths = []
        ACC = self.ACC
        BP = self.BP
        DT = self.DT
        MS = self.MS
        PR = self.PR
        PC = self.PC
        PA = self.PA
        gk = self._GK_CD + 1
        if not 1 < gk:
            gk = 1
        radius_kick = KR - 0.08
        radius_body = PR + self.BR
        bp40 = BP[40]
        KS = self._KEEPER_KS
        px, py, pvx, pvy = self._MP[0]
        vrx = pvx * 0.9
        vry = pvy * 0.9
        xr = px + vrx * DT
        yr = py + vry * DT
        cmax = 0.0
        for frac in (-1.0, -0.5, 0.0, 0.5, 1.0):
            vx, vy = self._launch(gx - 0.5, frac * (hw - 0.15), 30.0)
            if vx >= -0.1 or bx + vx * bp40 > gx:
                continue
            lo = 1
            hi = 40
            while lo < hi:
                mid = (lo + hi) // 2
                if bx + vx * BP[mid] <= gx:
                    hi = mid
                else:
                    lo = mid + 1
            if abs(by + vy * BP[lo]) >= hw:
                continue
            keyed = []
            for k, bpk, coast, accelerate, cap in KS[lo]:
                tx = bx + vx * bpk
                ty = by + vy * bpk
                radius = radius_kick if k > gk else radius_body
                b1 = sqrt((tx - px) * (tx - px) + (ty - py) * (ty - py)) - cap - radius
                b2 = sqrt((tx - (xr + vrx * coast)) * (tx - (xr + vrx * coast)) + (ty - (yr + vry * coast)) * (ty - (yr + vry * coast))) - accelerate - radius
                keyed.append((b1 if b1 > b2 else b2, b1, b2, tx, ty, coast, accelerate, cap, radius))
            if keyed:
                if coast > cmax:
                    cmax = coast
                keyed.sort(key=_key0)
                paths.append(keyed)
        if not paths:
            return original
        choices = [original['movement'], norm(-pvx, -pvy), (0.0, 0.0), (1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0), (0.7071067811865476, 0.7071067811865476), (0.7071067811865476, -0.7071067811865476), (-0.7071067811865476, 0.7071067811865476), (-0.7071067811865476, -0.7071067811865476)]
        best = original
        best_score = None
        H = self.H
        xlo = gx + PR
        xhi = self.OPG - PR
        ylo = -H * 0.5 + PR
        yhi = H * 0.5 - PR
        npaths = len(paths)
        natural = range(npaths)
        order = natural
        gx55 = gx + 5.5
        index = -1
        for movement in choices:
            index += 1
            vx = pvx * 0.9 + movement[0] * ACC * DT
            vy = pvy * 0.9 + movement[1] * ACC * DT
            speed = sqrt(vx * vx + vy * vy)
            if speed > MS:
                vx, vy = (vx * MS / speed, vy * MS / speed)
            x = px + vx * DT
            x = xlo if x < xlo else xhi if x > xhi else x
            y = py + vy * DT
            y = ylo if y < ylo else yhi if y > yhi else y
            if index and x > gx55 and (x > px):
                continue
            step = sqrt((x - px) * (x - px) + (y - py) * (y - py))
            delta = sqrt((x - xr) * (x - xr) + (y - yr) * (y - yr)) + sqrt((vx - vrx) * (vx - vrx) + (vy - vry) * (vy - vry)) * cmax
            slack = step if step > delta else delta
            worst = -100.0
            total = 0.0
            rejected = False
            path_index = -1
            rooms = [0.0] * npaths
            for p_i in natural if index == 0 else order:
                path = paths[p_i]
                path_index += 1
                room = 100.0
                for base, b1, b2, tx, ty, coast, accelerate, cap, radius in path:
                    if base - slack - 1e-07 >= room:
                        break
                    if b2 - delta - 1e-07 >= room or b1 - step - 1e-07 >= room:
                        continue
                    dx = tx - x
                    dy = ty - y
                    lim = room + cap + radius
                    if lim < -1e-09 or (lim > 0.0 and dx * dx + dy * dy > lim * lim * 1.0000001):
                        continue
                    other = sqrt(dx * dx + dy * dy) - cap - radius
                    if other >= room:
                        continue
                    dx = tx - (x + vx * coast)
                    dy = ty - (y + vy * coast)
                    lim = room + accelerate + radius
                    if lim < -1e-09 or (lim > 0.0 and dx * dx + dy * dy > lim * lim * 1.0000001):
                        continue
                    need = sqrt(dx * dx + dy * dy) - accelerate - radius
                    if need < other:
                        need = other
                    if need < room:
                        room = need
                rooms[p_i] = room
                if room > worst:
                    worst = room
                total += room if -0.5 < room else -0.5
                if index and worst + 0.02 * (total - 0.5 * (npaths - path_index - 1)) >= best_score - 0.015 + 1e-09:
                    rejected = True
                    break
            if rejected:
                continue
            if index:
                total = 0.0
                for room in rooms:
                    total += room if -0.5 < room else -0.5
            score = worst + 0.02 * total
            if index == 0:
                best_score = score
                order = sorted(natural, key=lambda k: -rooms[k])
            elif score < best_score - 0.015:
                best_score, best = (score, {'movement': movement})
        return best

    def keeper(self, can_play):
        bx, by, vx, vy = self._B
        gx = self.MYG
        hw = self.GW / 2
        if can_play:
            pressure = self._near_opp
            if pressure > 8.0:
                pm, pv = self._pm_pass(0, pressure, -3.0)
                if pm is not None and pv > -3.0:
                    self._receiver = pm[0]
                    self._pass_tick = self._tick
                    return self.strike(pm[1][0], pm[1][1], 30.0, (0.0, 0.0))
            cx = _v7_bound_b1 if (_v7_bound_a1 := (gx + 45)) > (_v7_bound_b1 := (self.OPG - 4)) else _v7_bound_a1
            best = None
            bestv = None
            for t in ((cx, _v7_clip_lo2 if (_v7_clip_x2 := (by * 0.7)) < (_v7_clip_lo2 := (-15)) else 15 if _v7_clip_x2 > 15 else _v7_clip_x2), (cx, -18.0), (cx, 18.0)):
                v = self.lane(t[0], t[1], 22.0)
                if best is None or v > bestv:
                    best = t
                    bestv = v
            return self.strike(best[0], best[1], 30.0)
        dt = self.DT
        drag = self.DRAG
        px, py, pvx, pvy = self._MP[0]
        kr = self.KR
        ms = self.MS
        op = self._OP
        speed = sqrt(vx * vx + vy * vy)
        _v7_BP = self.BP
        bp = _v7_BP
        _v7_BR = self.BR
        if vx < -0.5 and speed > 2.0 and (bx + vx * bp[60] <= gx + _v7_BR + 1e-06):
            wally = self.WALLY
            goal_x = gx + _v7_BR
            path = None
            hit = False
            if abs(by + vy * bp[60]) < wally - 1e-06:
                bd = self.BD
                lo, hi = (1, 60)
                while lo < hi:
                    mid = (lo + hi) // 2
                    if bx + vx * bp[mid] <= goal_x:
                        hi = mid
                    else:
                        lo = mid + 1
                kstar = lo
                if kstar == 1 or vx * bd[kstar - 1] <= -0.3:
                    y = by + vy * bp[kstar]
                    hit = abs(y) <= hw + 0.8
                    if hit:
                        path = [(bx + vx * bp[k], by + vy * bp[k]) for k in range(1, kstar + 1)]
            else:
                x, y, wx, wy = (bx, by, vx, vy)
                path = []
                for k in range(1, 61):
                    x += wx * dt
                    y += wy * dt
                    wx *= drag
                    wy *= drag
                    if abs(y) > wally:
                        y = _v7_clip_lo3 if (_v7_clip_x3 := y) < (_v7_clip_lo3 := (-wally)) else _v7_clip_hi3 if _v7_clip_x3 > (_v7_clip_hi3 := wally) else _v7_clip_x3
                        wy = -wy * 0.75
                    path.append((x, y))
                    if x <= goal_x:
                        hit = abs(y) <= hw + 0.8
                        break
                    if wx > -0.3:
                        break
            if hit:
                body = 1.9
                chosen = None
                k = 0
                for pt in path:
                    k += 1
                    travel, d = self._keeper_reach(pt[0], pt[1], k - 1)
                    if d - body <= travel:
                        chosen = pt
                        break
                if chosen is None:
                    best = None
                    k = 0
                    for pt in path:
                        k += 1
                        travel, d = self._keeper_reach(pt[0], pt[1], k - 1)
                        s = travel - (d - body)
                        if best is None or s > best[0]:
                            best = (s, pt, k)
                    chosen = best[1]
                    chosen_tick = best[2]
                else:
                    chosen_tick = k
                coast = self.PC[_v7_bound_b4 if 60 > (_v7_bound_b4 := chosen_tick) else 60]
                ax = chosen[0] - (px + pvx * coast)
                ay = chosen[1] - (py + pvy * coast)
                n = _v7_bound_b5 if 1e-06 < (_v7_bound_b5 := sqrt(ax * ax + ay * ay)) else 1e-06
                return {'movement': (ax / n, ay / n)}
        lead = _v7_BP[10]
        sx = bx + vx * lead
        sy = by + vy * lead
        l1 = sqrt((sx - gx) * (sx - gx) + (sy + hw) * (sy + hw))
        l2 = sqrt((sx - gx) * (sx - gx) + (sy - hw) * (sy - hw))
        qy = hw * (l1 - l2) / (_v7_bound_b6 if 1e-06 < (_v7_bound_b6 := (l1 + l2)) else 1e-06)
        ux = sx - gx
        uy = sy - qy
        dist = sqrt(ux * ux + uy * uy)
        if dist > 1e-06:
            ux, uy = (ux / dist, uy / dist)
        else:
            ux, uy = (1.0, 0.0)
        if ux < 0.05:
            ux = 0.05
        _v7_KP_MIN = X_KPMIN
        depth = _v7_clip_lo7 if (_v7_clip_x7 := (_v7_KP_MIN + (24.0 - dist) * 0.3)) < (_v7_clip_lo7 := _v7_KP_MIN) else _v7_clip_hi7 if _v7_clip_x7 > (_v7_clip_hi7 := X_KPMAX) else _v7_clip_x7
        depth = _v7_bound_b9 if (_v7_bound_a9 := depth) > (_v7_bound_b9 := (_v7_bound_b8 if 0.8 < (_v7_bound_b8 := (dist - 4.0)) else 0.8)) else _v7_bound_a9
        target = (gx + ux * depth, qy + uy * depth)
        sweeping = False
        horizon = self.HORIZON40
        if (_v7_bound_b10 if (_v7_bound_a10 := bx) > (_v7_bound_b10 := (bx + vx * horizon)) else _v7_bound_a10) <= gx + 12:
            sweep_deadline = self._opponent_first_touch()
            hh = self.H / 2 - _v7_BR
            gx12 = gx + 12
            kr9 = kr * 0.9
            if abs(by) <= hh and abs(by + vy * bp[40]) <= hh:
                if vx < 0:
                    if bx + vx * bp[1] <= gx12:
                        k0 = 1
                    else:
                        lo, hi = (1, 40)
                        while lo < hi:
                            mid = (lo + hi) // 2
                            if bx + vx * bp[mid] <= gx12:
                                hi = mid
                            else:
                                lo = mid + 1
                        k0 = lo
                else:
                    k0 = 1
                for tick in range(k0, 41):
                    s = bp[tick]
                    x = bx + vx * s
                    if x < gx:
                        break
                    if x > gx12:
                        if vx >= 0:
                            break
                        continue
                    y = by + vy * s
                    dx = x - px
                    dy = y - py
                    t = tick * dt
                    lim = ms * t + kr9
                    if dx * dx + dy * dy > lim * lim * 1.0000001:
                        continue
                    d = sqrt(dx * dx + dy * dy)
                    toward = (dx * pvx + dy * pvy) / (_v7_bound_b11 if 0.01 < (_v7_bound_b11 := d) else 0.01)
                    reach = (_v7_bound_b13 if 0.0 < (_v7_bound_b13 := (ms * t - (_v7_bound_b12 if 0.0 < (_v7_bound_b12 := (ms - toward)) else 0.0) * 0.3)) else 0.0) + kr9
                    if d <= reach and tick + 3 < sweep_deadline:
                        target = (x, y)
                        sweeping = True
                        break
            else:
                x, y, wx, wy = (bx, by, vx, vy)
                for tick in range(1, 41):
                    x += wx * dt
                    y += wy * dt
                    wx *= drag
                    wy *= drag
                    if abs(y) > hh:
                        y = _v7_clip_lo14 if (_v7_clip_x14 := y) < (_v7_clip_lo14 := (-hh)) else _v7_clip_hi14 if _v7_clip_x14 > (_v7_clip_hi14 := hh) else _v7_clip_x14
                        wy *= -0.75
                    if x < gx:
                        break
                    if x > gx12:
                        continue
                    dx = x - px
                    dy = y - py
                    t = tick * dt
                    lim = ms * t + kr9
                    if dx * dx + dy * dy > lim * lim * 1.0000001:
                        continue
                    d = sqrt(dx * dx + dy * dy)
                    toward = (dx * pvx + dy * pvy) / (_v7_bound_b15 if 0.01 < (_v7_bound_b15 := d) else 0.01)
                    reach = (_v7_bound_b17 if 0.0 < (_v7_bound_b17 := (ms * t - (_v7_bound_b16 if 0.0 < (_v7_bound_b16 := (ms - toward)) else 0.0) * 0.3)) else 0.0) + kr9
                    if d <= reach and tick + 3 < sweep_deadline:
                        target = (x, y)
                        sweeping = True
                        break
        dx = target[0] - px
        dy = target[1] - py
        if sweeping:
            mx = dx * 2.5 - pvx * 0.25
            my = dy * 2.5 - pvy * 0.25
            n = _v7_bound_b18 if 1.0 < (_v7_bound_b18 := sqrt(mx * mx + my * my)) else 1.0
            return {'movement': (mx / n, my / n)}
        vmax = ms
        if dist < 36 and self._near_opp < kr + 2.5:
            vmax = 8.0
        _v7_KP_GAIN = 2.0
        dvx = dx * _v7_KP_GAIN
        dvy = dy * _v7_KP_GAIN
        dv = sqrt(dvx * dvx + dvy * dvy)
        if dv > vmax:
            dvx, dvy = (dvx * vmax / dv, dvy * vmax / dv)
        mx = dvx - 0.9 * pvx
        my = dvy - 0.9 * pvy
        n = _v7_bound_b19 if 1.0 < (_v7_bound_b19 := sqrt(mx * mx + my * my)) else 1.0
        return self._balanced_keeper({'movement': (mx / n, my / n)})

    def act(self, o):
        self._kick_body_cache = {}
        bx, by, bvx, bvy = self._B
        tick = self._tick
        MP = self._MP
        OP = self._OP
        OD = [sqrt((q[0] - bx) * (q[0] - bx) + (q[1] - by) * (q[1] - by)) for q in OP]
        self._near_opp = min(OD)
        n = len(MP)
        W = self.W
        _v7_OPG = self.OPG
        gx = _v7_OPG
        HZ = self.HZ
        sc = self._SCORE
        score0 = int(sc[0])
        score1 = int(sc[1])
        leading = False
        actions = {}
        if score1 > self._previous_opp_score:
            if self._restart_score == score1 - 1 and 0 <= tick - self._restart_seen_tick <= int(7 * HZ):
                self._fast_restart_threat = True
        self._previous_opp_score = score1
        ct = self._CT
        r2 = bx * bx + by * by
        still = sqrt(bvx * bvx + bvy * bvy) < 0.1
        if r2 < 0.25 and ct != 0 and still:
            start = self._restart_tick
            if start is None or tick == 0 or tick < start:
                start = tick
                self._restart_seen_tick = tick
                self._restart_score = score1
            self._restart_tick = start
            restart = tick - start <= int(3 * HZ) + 1
        else:
            self._restart_tick = None
            restart = False
        own_restart = r2 < 0.25 and ct == 0 and still
        if own_restart:
            if self._own_restart_tick is None or tick < self._own_restart_tick:
                self._own_restart_tick = tick
            waited = tick - self._own_restart_tick
        else:
            self._own_restart_tick = None
            waited = 0
        _v7_KO_X = 14.0
        _v7_KO_Y = 12.0
        if own_restart and waited < 45:
            actions[0] = self.keeper(False)
            outfield = sorted(range(1, n), key=lambda j: sqrt(MP[j][0] * MP[j][0] + MP[j][1] * MP[j][1]))
            taker = outfield[0]
            rest = outfield[1:]
            spots = {}
            if len(rest) >= 2:
                cover = min(rest, key=lambda j: MP[j][0])
                spots[cover] = (-14.0, _v7_clip_lo1 if (_v7_clip_x1 := MP[cover][1]) < (_v7_clip_lo1 := (-8)) else 8 if _v7_clip_x1 > 8 else _v7_clip_x1)
                for j in rest:
                    if j != cover:
                        spots[j] = (_v7_KO_X, _v7_KO_Y if MP[j][1] >= 0 else -_v7_KO_Y)
            else:
                for j in rest:
                    spots[j] = (_v7_KO_X, _v7_KO_Y if MP[j][1] >= 0 else -_v7_KO_Y)
            spots[taker] = (bx - 1.6, by)
            for j in range(1, n):
                sx, sy = spots[j]
                actions[j] = {'movement': self._record_support_move(j, sx, sy)}
            return actions
        if ct == 1 and self._last_possession == 0:
            self._loss_tick = tick
        if ct in (0, 1):
            self._last_possession = ct
        if restart:
            kicker = None
            kd = float('inf')
            for j in range(n):
                if self._CK[j]:
                    d = sqrt((MP[j][0] - bx) * (MP[j][0] - bx) + (MP[j][1] - by) * (MP[j][1] - by))
                    if kicker is None or d < kd:
                        kicker = j
                        kd = d
            actions[0] = self.keeper(kicker == 0)
            limit = self.CCR + 2
            for j in range(1, n):
                x, y = (MP[j][0], MP[j][1])
                if sqrt(x * x + y * y) < limit + 1:
                    _unit3x = x
                    _unit3y = y
                    _unit3d = sqrt(_unit3x * _unit3x + _unit3y * _unit3y)
                    if _unit3d > 1e-09:
                        ux = _unit3x / _unit3d
                        uy = _unit3y / _unit3d
                    else:
                        ux = 0.0
                        uy = 0.0
                    tx, ty = (ux * (limit + 2), uy * (limit + 2))
                elif self._fast_restart_threat and x < -15.0:
                    tx, ty = (_v7_bound_b2 if (_v7_bound_a2 := (-22.0)) > (_v7_bound_b2 := (-limit - 2.0)) else _v7_bound_a2, -3.0 if y < 0 else 3.0)
                else:
                    tx, ty = (x, y)
                actions[j] = {'movement': self._record_support_move(j, tx, ty)}
            if X_SCREEN:
                actions = restart_screen(self, actions, o)
            return actions
        rm = self._race_memo
        if rm is not None and rm[0] == tick:
            chaser, intercept = (rm[1], rm[2])
            self._race_arrival_tick = rm[3]
        else:
            chaser, intercept = self.race()
        self._support_chaser = chaser
        kicker = None
        kd = 0.0
        kr2 = self.KR2
        for j in range(n):
            q = MP[j]
            ddx = q[0] - bx
            ddy = q[1] - by
            if ddx * ddx + ddy * ddy <= kr2 and self._CK[j]:
                d = sqrt(ddx * ddx + ddy * ddy)
                if kicker is None or d < kd:
                    kicker = j
                    kd = d
        possession = self._tactical_possession(ct, kicker)
        attacking = possession == 0
        recent_loss = possession == 1 and tick - self._loss_tick <= int(0.45 * HZ)
        counterpress = False
        if not attacking and recent_loss and (bx > 2.0):
            nearby = 0
            for j in range(1, n):
                if self._MD[j] < 15.0:
                    nearby += 1
            escaped = possession == 1 and bx < 18.0 and (bvx < -9.0)
            counterpress = nearby >= 3 and (not escaped)
        compact_block = False
        if attacking and bx > 4.0:
            blockers = 0
            lo = bx - 3.0
            for q in OP:
                if lo <= q[0] <= gx and abs(q[1]) <= 14.0:
                    blockers += 1
            compact_block = blockers >= 3
        remaining = [j for j in range(1, n) if j != chaser]
        cover = min(remaining, key=lambda j: MP[j][0]) if remaining else None
        markers = [j for j in remaining if j != cover]
        role_of = [None] * n
        if cover is not None:
            role_of[cover] = 'cover'
        if attacking:
            if markers:
                low = min(markers, key=lambda j: MP[j][1])
                for j in markers:
                    role_of[j] = 'low' if j == low else 'high'
        else:
            carrier = min(range(len(OP)), key=OD.__getitem__)
            nm = len(markers)
            if counterpress:
                outlets = [k for k in range(len(OP)) if k != carrier]
                threats = sorted(outlets, key=OD.__getitem__)[:nm]
                if len(threats) < nm:
                    extras = [k for k in sorted(range(len(OP)), key=lambda k: OP[k][0]) if k != carrier and k not in threats]
                    threats += extras[:nm - len(threats)]
            else:
                outlets = [k for k in range(len(OP)) if possession != 1 or k != carrier]
                threats = sorted(outlets, key=lambda k: OP[k][0])[:nm]
            if nm == 2:
                m0, m1 = (MP[markers[0]], MP[markers[1]])
                t0, t1 = (OP[threats[0]], OP[threats[1]])
                if sqrt((m0[0] - (t1[0] - 3)) * (m0[0] - (t1[0] - 3)) + (m0[1] - t1[1]) * (m0[1] - t1[1])) + sqrt((m1[0] - (t0[0] - 3)) * (m1[0] - (t0[0] - 3)) + (m1[1] - t0[1]) * (m1[1] - t0[1])) < sqrt((m0[0] - (t0[0] - 3)) * (m0[0] - (t0[0] - 3)) + (m0[1] - t0[1]) * (m0[1] - t0[1])) + sqrt((m1[0] - (t1[0] - 3)) * (m1[0] - (t1[0] - 3)) + (m1[1] - t1[1]) * (m1[1] - t1[1])):
                    threats.reverse()
            for j, k in zip(markers, threats):
                role_of[j] = k
        actions[0] = self.keeper(kicker == 0)
        if kicker is not None and kicker != 0:
            actions[kicker] = self.on_ball(kicker, False)
        H = self.H
        _v7_MYG = self.MYG
        for j in range(1, n):
            if j == kicker:
                continue
            if j == chaser:
                tx, ty = intercept
                if ct == 1 and self._MD[j] < 8.0 and (self._near_opp <= self.KR + 1.0):
                    _unit4x = _v7_MYG - bx
                    _unit4y = -by
                    _unit4d = sqrt(_unit4x * _unit4x + _unit4y * _unit4y)
                    if _unit4d > 1e-09:
                        ux = _unit4x / _unit4d
                        uy = _unit4y / _unit4d
                    else:
                        ux = 0.0
                        uy = 0.0
                    tx += ux * 0.7
                    ty += uy * 0.7
                actions[j] = {'movement': self._record_support_move(j, tx, ty)}
                continue
            if j == cover and (not attacking):
                actions[j] = {}
                continue
            role = role_of[j]
            if role == 'cover':
                tx = _v7_clip_lo3 if (_v7_clip_x3 := (bx - X_COVD)) < (_v7_clip_lo3 := (-W / 2 + 7)) else X_COVMAX if _v7_clip_x3 > X_COVMAX else _v7_clip_x3
                ty = _v7_clip_lo4 if (_v7_clip_x4 := (by * 0.48)) < (_v7_clip_lo4 := (-11)) else 11 if _v7_clip_x4 > 11 else _v7_clip_x4
                if bx < 15 and ct == 1:
                    gap = 6.0 if (_v7_clip_x5 := ((bx - _v7_MYG) * 0.3)) < 6.0 else 17.0 if _v7_clip_x5 > 17.0 else _v7_clip_x5
                    cx = _v7_clip_lo6 if (_v7_clip_x6 := (bx - gap)) < (_v7_clip_lo6 := (-W / 2 + 5)) else 3 if _v7_clip_x6 > 3 else _v7_clip_x6
                    tx = cx
                    ty = _v7_clip_lo8 if (_v7_clip_x8 := (by * (cx + W / 2) / (_v7_bound_b7 if 1 < (_v7_bound_b7 := (bx + W / 2)) else 1))) < (_v7_clip_lo8 := (-20)) else 20 if _v7_clip_x8 > 20 else _v7_clip_x8
            elif role == 'low' or role == 'high':
                sign = -1 if role == 'low' else 1
                if compact_block:
                    if sign > 0:
                        tx = _v7_bound_b10 if (_v7_bound_a10 := (gx - 8.0)) > (_v7_bound_b10 := (bx + 17.0 + (0.0 if (_v7_clip_x9 := ((bx - 4.0) * 0.4)) < 0.0 else 6.0 if _v7_clip_x9 > 6.0 else _v7_clip_x9))) else _v7_bound_a10
                        ty = _v7_clip_lo11 if (_v7_clip_x11 := (-0.15 * by + 6.0)) < (_v7_clip_lo11 := (-15.0)) else 15.0 if _v7_clip_x11 > 15.0 else _v7_clip_x11
                    else:
                        tx = _v7_bound_b13 if (_v7_bound_a13 := (gx - 11.0)) > (_v7_bound_b13 := (bx + 14.0 + (0.0 if (_v7_clip_x12 := ((bx - 4.0) * 0.4)) < 0.0 else 6.0 if _v7_clip_x12 > 6.0 else _v7_clip_x12))) else _v7_bound_a13
                        ty = _v7_clip_lo14 if (_v7_clip_x14 := (0.15 * by - 11.0)) < (_v7_clip_lo14 := (-18.0)) else 18.0 if _v7_clip_x14 > 18.0 else _v7_clip_x14
                    tx = _v7_clip_lo15 if (_v7_clip_x15 := tx) < (_v7_clip_lo15 := (-10)) else _v7_clip_hi15 if _v7_clip_x15 > (_v7_clip_hi15 := (W / 2 - 4)) else _v7_clip_x15
                elif sign > 0 and bx > 10:
                    tx = _v7_bound_b17 if (_v7_bound_a17 := (gx - 9)) > (_v7_bound_b17 := (_v7_bound_b16 if (_v7_bound_a16 := (bx + 8.0)) < (_v7_bound_b16 := (bx + 20)) else _v7_bound_a16)) else _v7_bound_a17
                    ty = _v7_clip_lo18 if (_v7_clip_x18 := (-0.25 * by - 4)) < (_v7_clip_lo18 := (-13.0)) else 13.0 if _v7_clip_x18 > 13.0 else _v7_clip_x18
                    tx = _v7_clip_lo19 if (_v7_clip_x19 := tx) < (_v7_clip_lo19 := (-10)) else _v7_clip_hi19 if _v7_clip_x19 > (_v7_clip_hi19 := (W / 2 - 4)) else _v7_clip_x19
                elif gx - bx < 24 and sign > 0:
                    tx = _v7_bound_b20 if (_v7_bound_a20 := (bx + 6)) < (_v7_bound_b20 := (gx - 10)) else _v7_bound_a20
                    ty = by * 0.12 + 3.5
                    tx = _v7_clip_lo21 if (_v7_clip_x21 := tx) < (_v7_clip_lo21 := (-10)) else _v7_clip_hi21 if _v7_clip_x21 > (_v7_clip_hi21 := (W / 2 - 4)) else _v7_clip_x21
                    ty = _v7_clip_lo22 if (_v7_clip_x22 := ty) < (_v7_clip_lo22 := (-H / 2 + 3)) else _v7_clip_hi22 if _v7_clip_x22 > (_v7_clip_hi22 := (H / 2 - 3)) else _v7_clip_x22
                else:
                    tx = _v7_clip_lo23 if (_v7_clip_x23 := (bx + (32.0 if bx < 5.0 else 18.0))) < (_v7_clip_lo23 := (-15)) else _v7_clip_hi23 if _v7_clip_x23 > (_v7_clip_hi23 := (W / 2 - 5)) else _v7_clip_x23
                    ty = _v7_clip_lo24 if (_v7_clip_x24 := (by * 0.22 + sign * 8.5)) < (_v7_clip_lo24 := (-H / 2 + 3)) else _v7_clip_hi24 if _v7_clip_x24 > (_v7_clip_hi24 := (H / 2 - 3)) else _v7_clip_x24
                if bx > 5 and (not self._efficient_attack):
                    bt = None
                    bv = None
                    for cx, cy in ((tx, ty), (tx - 5, ty), (tx, _v7_clip_lo30 if (_v7_clip_x30 := (ty - 5)) < (_v7_clip_lo30 := (-25)) else 25 if _v7_clip_x30 > 25 else _v7_clip_x30), (tx, _v7_clip_lo31 if (_v7_clip_x31 := (ty + 5)) < (_v7_clip_lo31 := (-25)) else 25 if _v7_clip_x31 > 25 else _v7_clip_x31)):
                        space = 1000000000.0
                        for q in OP:
                            s_ = sqrt((q[0] - cx) * (q[0] - cx) + (q[1] - cy) * (q[1] - cy))
                            if s_ < space:
                                space = s_
                        rest_ = (8 if (_v7_bound_a32 := space) > 8 else _v7_bound_a32) - 0.25 * sqrt((cx - tx) * (cx - tx) + (cy - ty) * (cy - ty))
                        if bv is not None and 10 + rest_ <= bv:
                            continue
                        stop = (bv - rest_) / 2.0 - 1e-08 if bv is not None else -1e+100
                        room = self.lane(cx, cy, 25.0, cap=5.0, reject_below=stop)
                        v = (5 if (_v7_bound_a33 := room) > 5 else _v7_bound_a33) * 2 + rest_
                        if bv is None or v > bv:
                            bv = v
                            bt = (cx, cy)
                    tx, ty = bt
            elif role is not None:
                x, y = (OP[role][0], OP[role][1])
                mw = 0.78
                mx = x * mw + bx * (1.0 - mw) - 1.0
                my = y * mw + by * (1.0 - mw)
                tx = _v7_clip_lo35 if (_v7_clip_x35 := mx) < (_v7_clip_lo35 := (-W / 2 + 3)) else _v7_clip_hi35 if _v7_clip_x35 > (_v7_clip_hi35 := (_v7_bound_b34 if (_v7_bound_a34 := (-W / 2 + 3)) < (_v7_bound_b34 := (bx - 2)) else _v7_bound_a34)) else _v7_clip_x35
                ty = _v7_clip_lo36 if (_v7_clip_x36 := my) < (_v7_clip_lo36 := (-24)) else 24 if _v7_clip_x36 > 24 else _v7_clip_x36
            else:
                tx, ty = (MP[j][0], MP[j][1])
            actions[j] = {'movement': self._record_support_move(j, tx, ty, True)}
        _v7_BR = self.BR
        _v7_WALLY = self.WALLY
        if not attacking and cover is not None and (cover != kicker) and (cover != chaser):
            lead = self.BP[12]
            cbx = _v7_clip_lo37 if (_v7_clip_x37 := (bx + bvx * lead)) < (_v7_clip_lo37 := (_v7_MYG + _v7_BR)) else _v7_clip_hi37 if _v7_clip_x37 > (_v7_clip_hi37 := (_v7_OPG - _v7_BR)) else _v7_clip_x37
            cby = _v7_clip_lo38 if (_v7_clip_x38 := (by + bvy * lead)) < (_v7_clip_lo38 := (-_v7_WALLY)) else _v7_clip_hi38 if _v7_clip_x38 > (_v7_clip_hi38 := _v7_WALLY) else _v7_clip_x38
            depth = 6.0 if (_v7_clip_x39 := ((cbx - _v7_MYG) * 0.46)) < 6.0 else 20.0 if _v7_clip_x39 > 20.0 else _v7_clip_x39
            tx = _v7_clip_lo40 if (_v7_clip_x40 := (cbx - depth)) < (_v7_clip_lo40 := (_v7_MYG + 4.0)) else 2.0 if _v7_clip_x40 > 2.0 else _v7_clip_x40
            ty = cby * (_v7_bound_b42 if 1.0 > (_v7_bound_b42 := ((tx - _v7_MYG) / (_v7_bound_b41 if 1.0 < (_v7_bound_b41 := (cbx - _v7_MYG)) else 1.0))) else 1.0)
            actions[cover] = {'movement': self._record_support_move(cover, tx, _v7_clip_lo43 if (_v7_clip_x43 := ty) < (_v7_clip_lo43 := (-19.0)) else 19.0 if _v7_clip_x43 > 19.0 else _v7_clip_x43, True)}
        if kicker is not None:
            actions[kicker] = self._guard_own_goal(actions[kicker], kicker)
        return actions

    def _tactical_possession(self, ct, kicker):
        if kicker is not None:
            return 0
        bx, by, vx, vy = self._B
        md = min(self._MD[1:])
        od = self._near_opp
        _v7_KR = self.KR
        if od < _v7_KR + 0.6 and md > od + 1.0:
            return 1
        if md < _v7_KR + 0.6 and od > md + 1.0:
            return 0
        return ct

    def _cruise_on_ball(self, i):
        bx, by, bvx, bvy = self._B
        gx = self.OPG
        if gx - bx < 30.0:
            mouth = self.GW / 2 - self.BR - 0.3
            best = None
            quality = 0.5
            for gy in (-0.67 * mouth, 0.0, 0.67 * mouth):
                action = self.strike(gx + 0.5, gy, 30.0)
                launch = self._launch_velocity(action)
                if self._self_blocks_kick(i, action, launch) or not self._scores_in_free_flight(action, launch):
                    continue
                room = self._flight_shot_room(gx + 0.5, gy, 30.0, 4.5, launch, quality)
                if room > quality:
                    quality = room
                    best = action
            if best is not None:
                return best
        angle = atan2(-by, gx - bx)
        dt = self.DT
        drag = self.DRAG
        travel = dt * (1 + drag + drag ** 2 + drag ** 3 + drag ** 4)
        acc = self.ACC * dt
        ms = self.MS
        p0x, p0y, p0vx, p0vy = self._MP[i]
        hlim = self.H / 2 - 2
        near = gx - bx < 22
        gap = sqrt((gx - bx) * (gx - bx) + by * by)
        op = self._OP
        best = None
        best_score = -1e+100
        for offset in (0.0, -0.6, 0.6):
            a = angle + offset
            ux = cos(a)
            uy = sin(a)
            if abs(by + uy * 5) > hlim or bx + ux * 5 > gx - 1:
                continue
            movement = self.move(i, bx + ux * 5, by + uy * 5)
            px, py, vx, vy = (p0x, p0y, p0vx, p0vy)
            for _ in range(5):
                vx = vx * 0.9 + movement[0] * acc
                vy = vy * 0.9 + movement[1] * acc
                v = sqrt(vx * vx + vy * vy)
                if v > ms:
                    vx *= ms / v
                    vy *= ms / v
                px += vx * dt
                py += vy * dt
            tx = px + ux * 1.25
            ty = py + uy * 1.25
            speed = sqrt((tx - bx) * (tx - bx) + (ty - by) * (ty - by)) / travel
            speed = 3.5 if speed < 3.5 else 11.0 if speed > 11.0 else speed
            action = self.strike(tx, ty, speed, movement)
            wx, wy = self._launch_velocity(action)
            ex = bx + wx * travel
            ey = by + wy * travel
            forward = gap - sqrt((gx - ex) * (gx - ex) + ey * ey) if near else ex - bx
            sep = 5.0
            for q in op:
                d = sqrt((q[0] + q[2] * 0.2 - ex) * (q[0] + q[2] * 0.2 - ex) + (q[1] + q[3] * 0.2 - ey) * (q[1] + q[3] * 0.2 - ey))
                if d < sep:
                    sep = d
            score = forward * 1.5 + sep * 2.0 - abs(ey) * 0.025
            if score > best_score:
                best_score = score
                best = action
        if best is None:
            return self.strike(gx - 4, 0, 8.5, self.move(i, gx - 4, 0))
        return best
    _legacy_on_ball = on_ball

    def on_ball(self, i, leading):
        _fixed_MYG = self.MYG
        bx, by, vx, vy = self._B
        if bx > 0.0 and sqrt(vx * vx + vy * vy) < 6.0 and (self._tick - getattr(self, '_duel_wait_tick', -1000) > 8):
            _unit5x = _fixed_MYG - bx
            _unit5y = -by
            _unit5d = sqrt(_unit5x * _unit5x + _unit5y * _unit5y)
            if _unit5d > 1e-09:
                ux = _unit5x / _unit5d
                uy = _unit5y / _unit5d
            else:
                ux = 0.0
                uy = 0.0
            px, py, _, _ = self._MP[i]
            goal_side = (px - bx) * ux + (py - by) * uy > 0.4
            ready = [q for q, cd in zip(self._OP, self._op_cooldowns()) if goal_side and cd == 0 and (sqrt((q[0] - bx) * (q[0] - bx) + (q[1] - by) * (q[1] - by)) < self.KR - 0.1) and ((q[0] - bx) * ux + (q[1] - by) * uy < 0.4)]
            if ready:
                self._duel_wait_tick = self._tick
                _unit6x = _fixed_MYG - bx
                _unit6y = -by
                _unit6d = sqrt(_unit6x * _unit6x + _unit6y * _unit6y)
                if _unit6d > 1e-09:
                    ux = _unit6x / _unit6d
                    uy = _unit6y / _unit6d
                else:
                    ux = 0.0
                    uy = 0.0
                return {'movement': self.move(i, bx + ux * 1.6, by + uy * 1.6)}
        if self._cruise:
            return self._cruise_on_ball(i)
        return self._legacy_on_ball(i, leading)

    def _touch_position(self, i, movement):
        _fixed_ACC = self.ACC
        _fixed_DT = self.DT
        _fixed_H = self.H
        _fixed_MS = self.MS
        _fixed_PR = self.PR
        x, y, vx, vy = self._MP[i]
        vx = 0.9 * vx + movement[0] * _fixed_ACC * _fixed_DT
        vy = 0.9 * vy + movement[1] * _fixed_ACC * _fixed_DT
        speed = sqrt(vx * vx + vy * vy)
        if speed > _fixed_MS:
            vx *= _fixed_MS / speed
            vy *= _fixed_MS / speed
        return (clip(x + vx * _fixed_DT, self.MYG + _fixed_PR, self.OPG - _fixed_PR), clip(y + vy * _fixed_DT, -_fixed_H * 0.5 + _fixed_PR, _fixed_H * 0.5 - _fixed_PR))

    def _touch_clear(self, i, movement, actions, margin=0.08):
        _fixed_DT = self.DT
        x, y = self._touch_position(i, movement)
        if sqrt((x - self._B[0]) * (x - self._B[0]) + (y - self._B[1]) * (y - self._B[1])) > self.KR - margin:
            return False
        limit = 2.0 * self.PR + 0.16
        for j in range(len(self._MP)):
            if i == j:
                continue
            qx, qy = self._touch_position(j, actions.get(j, {}).get('movement', (0.0, 0.0)))
            if sqrt((qx - x) * (qx - x) + (qy - y) * (qy - y)) < limit:
                return False
        for qx, qy, vx, vy in self._OP:
            if sqrt((qx + 0.9 * vx * _fixed_DT - x) * (qx + 0.9 * vx * _fixed_DT - x) + (qy + 0.9 * vy * _fixed_DT - y) * (qy + 0.9 * vy * _fixed_DT - y)) < limit + 0.05:
                return False
        return True
    _pre_first_touch_act = act

    def act(self, o):
        actions = self._pre_first_touch_act(o)
        bx, by, vx, vy = self._B
        if bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2:
            return actions
        if any(self._CK):
            return actions
        if 'all' == 'attack' and bx < 0.0:
            return actions
        if 'all' == 'defend' and bx > 15.0:
            return actions
        if 'all' == 'pressure' and self._near_opp > 7.0:
            return actions
        options = []
        for i in range(len(self._MP)):
            if self._MD[i] > self.KR + self.MS * self.DT + 0.02 or self._MINE[i].kick_cooldown_ticks != 0:
                continue
            movement = actions.get(i, {}).get('movement', (0.0, 0.0))
            x, y = self._touch_position(i, movement)
            if sqrt((x - bx) * (x - bx) + (y - by) * (y - by)) <= self.KR - 0.08:
                options.append((sqrt((x - bx) * (x - bx) + (y - by) * (y - by)), i, movement))
        if not options:
            return actions
        fields = ('_receiver', '_pass_tick', '_duel_wait_tick', '_packed')
        saved = {key: getattr(self, key, None) for key in fields}
        for _, i, run in sorted(options):
            for key, value in saved.items():
                setattr(self, key, value)
            trial = self.keeper(True) if i == 0 else self.on_ball(i, False)
            if not trial.get('kick_power', 0.0):
                continue
            movement = trial.get('movement', (0.0, 0.0))
            if not self._touch_clear(i, movement, actions):
                continue
                trial = dict(trial)
                trial['movement'] = run
                if not self._touch_clear(i, run, actions) or self._self_blocks_kick(i, trial):
                    continue
            trial = self._guard_own_goal(trial, i)
            if trial.get('kick_power', 0.0):
                actions[i] = trial
                self._early_touches += 1
                return actions
        for key, value in saved.items():
            setattr(self, key, value)
        return actions
    _v13_cycle_base_act = act

    def act(self, o):
        if not self._phys:
            self._init_physics(o)
        ball = o.ball
        bx, by = ball.position
        vx, vy = ball.velocity
        tick = o.tick
        self._B = (bx, by, vx, vy)
        self._tick = tick
        self._LT = ball.last_touch
        mine = o.my_players
        others = o.opponents
        self._MP = [p.position + p.velocity for p in mine]
        self._OP = [p.position + p.velocity for p in others]
        self._OPPONENTS = others
        self._OP_CD = None
        self._MINE = mine
        self._GK_CD = int(mine[0].kick_cooldown_ticks)
        self._lane_data = None
        self._MD = [sqrt((p[0] - bx) * (p[0] - bx) + (p[1] - by) * (p[1] - by)) for p in self._MP]
        self._CK = tuple((self._MD[i] <= self.KR + 0.01 and o.can_kick(i) for i in range(len(mine))))
        self._CT = ball.controlling_team
        score = o.score
        self._SCORE = score
        if self._cycle_score != score:
            self._cycle_score = score
            self._cycle_kicks = []
            self._cycle_until = -1
        history = [r for r in self._cycle_kicks if 0 < tick - r[0] <= 60]
        self._cycle_kicks = history
        eligible = bx > self.OPG - 28.0 and score[0] <= score[1]
        if eligible:
            packed = sum((q[0] > bx - 2.0 and abs(q[1] - by * 0.5) < 14.0 for q in self._OP))
            eligible = packed >= 3
        if eligible:
            eligible = sum((q[0] > self.OPG - 5.0 and abs(q[1]) < self.GW * 0.5 + 2.0 and (sqrt(q[2] * q[2] + q[3] * q[3]) < 1.0) for q in self._OP)) >= 4
        if eligible and tick >= self._cycle_until:
            repeats = sum((sqrt((r[1] - bx) * (r[1] - bx) + (r[2] - by) * (r[2] - by)) < 0.6 and sqrt((r[3] - vx) * (r[3] - vx) + (r[4] - vy) * (r[4] - vy)) < 2.0 for r in history))
            if repeats >= 3:
                self._cycle_until = tick + 40
                self._cycle_kicks = []
                self._cycle_interventions += 1
        self._cycle_hold_shot = eligible and tick < self._cycle_until
        actions = self._v13_cycle_base_act(o)
        if eligible:
            for i, action in actions.items():
                if action.get('kick_power', 0.0) < 0.6 or self._MINE[i].kick_cooldown_ticks != 0:
                    continue
                x, y = self._touch_position(i, action.get('movement', (0.0, 0.0)))
                if sqrt((x - bx) * (x - bx) + (y - by) * (y - by)) <= self.KR - 0.02:
                    self._cycle_kicks.append((tick, bx, by, vx, vy))
        return actions

    def _op_cooldowns(self):
        cooldowns = self._OP_CD
        if cooldowns is None:
            cooldowns = [int(p.kick_cooldown_ticks) for p in self._OPPONENTS]
            self._OP_CD = cooldowns
        return cooldowns

    def _record_support_move(self, i, tx, ty, avoid=False):
        self._support_intents[i] = (tx, ty, avoid)
        return self.move(i, tx, ty, avoid)
    _v15_complete_act = act

    def act(self, o):
        ball = o.ball
        bx, by = ball.position
        vx, vy = ball.velocity
        tick = o.tick
        score = o.score
        ct = ball.controlling_team
        buffer = score[0] - score[1] >= 3
        self._efficient_attack = (buffer or _EFF_ALL) and bx > _EFF_X and (ct != 1)
        self._cruise = _CRUISE and score[0] - score[1] >= _KICK_CRUISE_LEAD and (bx > _CRUISE_X) and (ct != 1)
        if buffer:
            quiet = self._phys and tick > 36 and (0 < tick - self._fast_last_full < 10) and (self._fast_score == score) and (self._fast_ct == ct) and (not (bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2))
        else:
            quiet = self._phys and bx >= -10.0 and (tick > 36) and (0 < tick - self._fast_last_full < _QUIET_WINDOW) and (self._fast_score == score) and (ct != 1) and (self._fast_ct == ct) and (vx >= -6.0) and (not (bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2))
        if quiet:
            previous = self._fast_ball
            quiet = sqrt((vx - previous[2] * self.DRAG) * (vx - previous[2] * self.DRAG) + (vy - previous[3] * self.DRAG) * (vy - previous[3] * self.DRAG)) <= 1.5
        if quiet:
            mine = o.my_players
            mp = [p.position + p.velocity for p in mine]
            distances = [sqrt((p[0] - bx) * (p[0] - bx) + (p[1] - by) * (p[1] - by)) for p in mp]
            threshold = self.KR + self.MS * self.DT + 0.02
            quiet = not any((p.kick_cooldown_ticks == 0 and distances[i] <= threshold for i, p in enumerate(mine)))
        if quiet:
            self._B = (bx, by, vx, vy)
            self._MP = mp
            self._MD = distances
            self._tick = tick
            self._LT = ball.last_touch
            self._GK_CD = int(mine[0].kick_cooldown_ticks)
            chaser, intercept = self.race()
            quiet = chaser == self._support_chaser
            if quiet:
                quiet = all((j == chaser or j in self._support_intents or (not self._fast_actions.get(j, {})) for j in range(1, len(mp))))
        if quiet:
            actions = {0: self.keeper(False)}
            for j in range(1, len(mp)):
                if j == chaser:
                    actions[j] = {'movement': self.move(j, intercept[0], intercept[1])}
                elif j in self._support_intents:
                    tx, ty, avoid = self._support_intents[j]
                    actions[j] = {'movement': self.move(j, tx, ty, avoid)}
                else:
                    actions[j] = {}
            self._fast_frames += 1
        else:
            self._support_intents = {}
            actions = self._v15_complete_act(o)
            self._fast_actions = dict(actions)
            self._fast_last_full = tick
            self._fast_score = score
            self._full_frames += 1
        self._fast_ct = ct
        self._fast_ball = (bx, by, vx, vy)
        return actions
import os as _os
_BASE_ACT = MyTeam.act
_REUSE_LEAD = int(_os.environ.get('RU_LEAD', 6))
_REUSE_CLOSE = 1
_REUSE_DEF_X = -10.0
_CRUISE_LEAD = int(_os.environ.get('CRUISE_LEAD', 2))
_CRUISE_DEFX = float(_os.environ.get('CRUISE_DEFX', 1000.0))
_ULTRA_LEAD = int(_os.environ.get('ULTRA_LEAD', 3))
_ULTRA_X = float(_os.environ.get('ULTRA_X', 0.0))
_REUSE_ULTRA = int(_os.environ.get('RU_ULTRA', 10))
_CRUISE_TICK = bool(int(_os.environ.get('CRUISE_TICK', 1)))

def _cruise_act(self, o):
    ball = o.ball
    bx, by = ball.position
    vx, vy = ball.velocity
    mine = o.my_players
    others = o.opponents
    MP = [p.position + p.velocity for p in mine]
    OP = [p.position + p.velocity for p in others]
    self._B = (bx, by, vx, vy)
    self._tick = o.tick
    self._LT = ball.last_touch
    self._MP = MP
    self._OP = OP
    self._OPPONENTS = others
    self._OP_CD = None
    self._MINE = mine
    self._lane_data = None
    self._kick_body_cache = {}
    self._CT = ball.controlling_team
    self._SCORE = o.score
    self._previous_opp_score = int(o.score[1])
    self._restart_tick = None
    self._own_restart_tick = None
    MD = [sqrt((p[0] - bx) * (p[0] - bx) + (p[1] - by) * (p[1] - by)) for p in MP]
    self._MD = MD
    self._GK_CD = int(mine[0].kick_cooldown_ticks)
    near_opp = 1000000000.0
    for q in OP:
        d = sqrt((q[0] - bx) * (q[0] - bx) + (q[1] - by) * (q[1] - by))
        if d < near_opp:
            near_opp = d
    self._near_opp = near_opp
    n = len(MP)
    kr = self.KR + 0.01
    kicker = None
    for j in range(1, n):
        if MD[j] <= kr and mine[j].kick_cooldown_ticks == 0 and (kicker is None or MD[j] < MD[kicker]):
            kicker = j
    actions = {}
    gy = by * 0.25
    gy = -2.5 if gy < -2.5 else 2.5 if gy > 2.5 else gy
    actions[0] = {'movement': self.move(0, self.MYG + 2.0, gy)}
    lead = self.BP[8]
    ix = bx + vx * lead
    iy = by + vy * lead
    chaser = None
    cd = 1000000000.0
    for j in range(1, n):
        if j == kicker:
            continue
        d = sqrt((MP[j][0] - ix) * (MP[j][0] - ix) + (MP[j][1] - iy) * (MP[j][1] - iy))
        if d < cd:
            cd = d
            chaser = j
    if kicker is not None:
        chaser = None
        actions[kicker] = self._guard_own_goal(self._cruise_on_ball(kicker), kicker)
    rest = [j for j in range(1, n) if j != kicker and j != chaser]
    W2 = self.W / 2
    if rest:
        cover = min(rest, key=lambda j: MP[j][0])
        tx = bx - 14.0
        tx = -W2 + 8 if tx < -W2 + 8 else 5.0 if tx > 5.0 else tx
        actions[cover] = {'movement': self.move(cover, tx, by * 0.4)}
        wide = sorted((j for j in rest if j != cover), key=lambda j: MP[j][1])
        lanes = (-10.0, 10.0) if len(wide) == 2 else (0.0,) * len(wide)
        for j, ly in zip(wide, lanes):
            tx = bx + 12.0
            tx = W2 - 6 if tx > W2 - 6 else tx
            actions[j] = {'movement': self.move(j, tx, ly + by * 0.2, True)}
    if chaser is not None:
        actions[chaser] = {'movement': self.move(chaser, ix, iy)}
    return actions

def _reuse_act(self, o):
    ball = o.ball
    bx, by = ball.position
    vx, vy = ball.velocity
    tick = o.tick
    st = self.__dict__.get('_ru')
    if st is not None and tick > 36 and self._phys:
        last_tick, last_score, last_ct, pbx, pby, pvx, pvy, last_actions = st
        age = tick - last_tick
        score = o.score
        if age > 0 and score == last_score and (ball.controlling_team == last_ct):
            diff = last_score[0] - last_score[1]
            lead = diff >= _CRUISE_LEAD
            if age <= (_REUSE_ULTRA if diff >= _ULTRA_LEAD else _REUSE_LEAD if lead else _REUSE_CLOSE) and ct != 1 and (lead or bx > _REUSE_DEF_X):
                drag = self.DRAG
                if sqrt((vx - pvx * drag) * (vx - pvx * drag) + (vy - pvy * drag) * (vy - pvy * drag)) <= 1.5 and (not (bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2)):
                    thr = self.KR + self.MS * self.DT + 0.02
                    for p in o.my_players:
                        if p.kick_cooldown_ticks == 0:
                            px, py = p.position
                            if sqrt((px - bx) * (px - bx) + (py - by) * (py - by)) <= thr:
                                break
                    else:
                        self._ru = (last_tick, last_score, last_ct, bx, by, vx, vy, last_actions)
                        return last_actions
    actions = None
    if _CRUISE_TICK and self._phys and (tick > 36):
        score = o.score
        diff = score[0] - score[1]
        if (diff >= _CRUISE_LEAD and bx > _CRUISE_X and (ball.controlling_team != 1 or bx > _CRUISE_DEFX) or (diff >= _ULTRA_LEAD and bx > _ULTRA_X)) and (not (bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2)):
            actions = _cruise_act(self, o)
    if actions is None:
        actions = _BASE_ACT(self, o)
    self._ru = (tick, o.score, ball.controlling_team, bx, by, vx, vy, actions)
    return actions
MyTeam.act = _reuse_act
X_BLOCK = 1
X_BLK_X = 10.0
X_BLK_AHEAD = 1.5
X_BLK_NEAR = 3.0
_PRE_BLOCK_ACT = MyTeam.act

def _block_act(self, o):
    actions = _PRE_BLOCK_ACT(self, o)
    if not X_BLOCK or not self._phys:
        return actions
    ball = o.ball
    if ball.controlling_team != 1:
        return actions
    bx, by = ball.position
    if bx > X_BLK_X:
        return actions
    others = o.opponents
    carrier = None
    cd = X_BLK_NEAR
    for q in others:
        d = sqrt((q.position[0] - bx) * (q.position[0] - bx) + (q.position[1] - by) * (q.position[1] - by))
        if d < cd:
            cd = d
            carrier = q
    if carrier is None:
        return actions
    gx = self.MYG
    aimy = clip(by * 0.35, -self.GW * 0.35, self.GW * 0.35)
    ux, uy = norm(gx - bx, aimy - by)
    cvx, cvy = carrier.velocity
    speed = cvx * ux + cvy * uy
    if speed < 2.0:
        speed = 2.0
    mine = o.my_players
    self._MP = [p.position + p.velocity for p in mine]
    best = None
    best_k = 41
    kr = self.KR + 0.01
    sdt = speed * self.DT
    gx3 = gx + 3.0
    RAD = self.RAD
    PC = self.PC
    AP = self._AP
    CAP = self._RUN_CAP
    for j in range(1, len(mine)):
        p = mine[j]
        px, py = p.position
        if p.kick_cooldown_ticks == 0 and sqrt((px - bx) * (px - bx) + (py - by) * (py - by)) <= kr:
            return actions
        if (px - bx) * ux + (py - by) * uy < 1.0:
            continue
        pvx, pvy = p.velocity
        for k in range(2, best_k, 2):
            s = speed * k * self.DT + X_BLK_AHEAD
            tx = bx + ux * s
            ty = by + uy * s
            if tx < gx3:
                break
            dx = tx - px
            dy = ty - py
            lim = CAP[k] + RAD
            if dx * dx + dy * dy > lim * lim * 1.000001 + 1e-09:
                continue
            distance = sqrt(dx * dx + dy * dy)
            if distance <= RAD:
                ok = True
            else:
                toward = pvx * (dx / distance) + pvy * (dy / distance)
                if not 0.0 < toward:
                    toward = 0.0
                t = toward * PC[k] + AP[k]
                ok = distance <= (CAP[k] if t > CAP[k] else t) + RAD
            if ok:
                best = (k, j, tx, ty)
                best_k = k
                break
    if best is None:
        return actions
    _, j, tx, ty = best
    actions = dict(actions)
    actions[j] = {'movement': self.move(j, tx, ty)}
    return actions
MyTeam.act = _block_act
_V13_FIRST_TOUCH_ACT = MyTeam._v13_cycle_base_act

def _merged_act(self, o):
    ball = o.ball
    bx, by = ball.position
    vx, vy = ball.velocity
    tick = o.tick
    score = o.score
    ct = ball.controlling_team
    phys = self._phys
    actions = None
    st = self.__dict__.get('_ru')
    if st is not None and tick > 36 and phys:
        last_tick, last_score, last_ct, pbx, pby, pvx, pvy, last_actions = st
        age = tick - last_tick
        if age > 0 and score == last_score and (ct == last_ct):
            diff = last_score[0] - last_score[1]
            lead = diff >= _CRUISE_LEAD
            if age <= (_REUSE_ULTRA if diff >= _ULTRA_LEAD else _REUSE_LEAD if lead else _REUSE_CLOSE) and ct != 1 and (lead or bx > _REUSE_DEF_X):
                drag = self.DRAG
                if sqrt((vx - pvx * drag) * (vx - pvx * drag) + (vy - pvy * drag) * (vy - pvy * drag)) <= 1.5 and (not (bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2)):
                    thr = self.KR + self.MS * self.DT + 0.02
                    for p in o.my_players:
                        if p.kick_cooldown_ticks == 0:
                            px, py = p.position
                            if sqrt((px - bx) * (px - bx) + (py - by) * (py - by)) <= thr:
                                break
                    else:
                        self._ru = (last_tick, last_score, last_ct, bx, by, vx, vy, last_actions)
                        actions = last_actions
    if actions is None:
        if _CRUISE_TICK and phys and (tick > 36):
            diff = score[0] - score[1]
            if (diff >= _CRUISE_LEAD and bx > _CRUISE_X and (ct != 1 or bx > _CRUISE_DEFX) or (diff >= _ULTRA_LEAD and bx > _ULTRA_X)) and (not (bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2)):
                actions = _cruise_act(self, o)
        if actions is None:
            actions = _merged_v15(self, o, ball, bx, by, vx, vy, tick, score, ct)
        self._ru = (tick, score, ct, bx, by, vx, vy, actions)
    if not X_BLOCK or not self._phys:
        return actions
    if ct != 1:
        return actions
    if bx > X_BLK_X:
        return actions
    carrier = None
    cd = X_BLK_NEAR
    for q in o.opponents:
        qx, qy = q.position
        d = sqrt((qx - bx) * (qx - bx) + (qy - by) * (qy - by))
        if d < cd:
            cd = d
            carrier = q
    if carrier is None:
        return actions
    gx = self.MYG
    aimy = clip(by * 0.35, -self.GW * 0.35, self.GW * 0.35)
    ux, uy = norm(gx - bx, aimy - by)
    cvx, cvy = carrier.velocity
    speed = cvx * ux + cvy * uy
    if speed < 2.0:
        speed = 2.0
    mine = o.my_players
    self._MP = [p.position + p.velocity for p in mine]
    best = None
    best_k = 41
    kr = self.KR + 0.01
    gx3 = gx + 3.0
    RAD = self.RAD
    PC = self.PC
    AP = self._AP
    CAP = self._RUN_CAP
    CAPR = self._CAPR
    DT = self.DT
    for j in range(1, len(mine)):
        p = mine[j]
        px, py = p.position
        if p.kick_cooldown_ticks == 0 and sqrt((px - bx) * (px - bx) + (py - by) * (py - by)) <= kr:
            return actions
        if (px - bx) * ux + (py - by) * uy < 1.0:
            continue
        pvx, pvy = p.velocity
        h = abs((px - bx) * uy - (py - by) * ux) - 1e-06
        k0 = _bisect_left(CAPR, h, 2, best_k) if h > 0.0 else 2
        if k0 & 1:
            k0 += 1
        for k in range(k0, best_k, 2):
            s = speed * k * DT + X_BLK_AHEAD
            tx = bx + ux * s
            ty = by + uy * s
            if tx < gx3:
                break
            dx = tx - px
            dy = ty - py
            lim = CAP[k] + RAD
            if dx * dx + dy * dy > lim * lim * 1.000001 + 1e-09:
                continue
            distance = sqrt(dx * dx + dy * dy)
            if distance <= RAD:
                ok = True
            else:
                toward = pvx * (dx / distance) + pvy * (dy / distance)
                if not 0.0 < toward:
                    toward = 0.0
                t = toward * PC[k] + AP[k]
                ok = distance <= (CAP[k] if t > CAP[k] else t) + RAD
            if ok:
                best = (k, j, tx, ty)
                best_k = k
                break
    if best is None:
        return actions
    _, j, tx, ty = best
    actions = dict(actions)
    actions[j] = {'movement': self.move(j, tx, ty)}
    return actions

def _merged_v15(self, o, ball, bx, by, vx, vy, tick, score, ct):
    buffer = score[0] - score[1] >= 3
    self._efficient_attack = (buffer or _EFF_ALL) and bx > _EFF_X and (ct != 1)
    self._cruise = _CRUISE and score[0] - score[1] >= _KICK_CRUISE_LEAD and (bx > _CRUISE_X) and (ct != 1)
    centre_still = bx * bx + by * by < 0.36 and sqrt(vx * vx + vy * vy) < 0.2
    if buffer:
        quiet = self._phys and tick > 36 and (0 < tick - self._fast_last_full < 10) and (self._fast_score == score) and (self._fast_ct == ct) and (not centre_still)
    else:
        quiet = self._phys and bx >= -10.0 and (tick > 36) and (0 < tick - self._fast_last_full < _QUIET_WINDOW) and (self._fast_score == score) and (ct != 1) and (self._fast_ct == ct) and (vx >= -6.0) and (not centre_still)
    if quiet:
        previous = self._fast_ball
        quiet = sqrt((vx - previous[2] * self.DRAG) * (vx - previous[2] * self.DRAG) + (vy - previous[3] * self.DRAG) * (vy - previous[3] * self.DRAG)) <= 1.5
    if quiet:
        mine = o.my_players
        mp = [p.position + p.velocity for p in mine]
        distances = [sqrt((p[0] - bx) * (p[0] - bx) + (p[1] - by) * (p[1] - by)) for p in mp]
        threshold = self.KR + self.MS * self.DT + 0.02
        for i, p in enumerate(mine):
            if p.kick_cooldown_ticks == 0 and distances[i] <= threshold:
                quiet = False
                break
    if quiet:
        self._B = (bx, by, vx, vy)
        self._MP = mp
        self._MD = distances
        self._tick = tick
        self._LT = ball.last_touch
        self._GK_CD = int(mine[0].kick_cooldown_ticks)
        chaser, intercept = self.race()
        self._race_memo = (tick, chaser, intercept, self._race_arrival_tick)
        quiet = chaser == self._support_chaser
        if quiet:
            si = self._support_intents
            fa = self._fast_actions
            for j in range(1, len(mp)):
                if not (j == chaser or j in si or (not fa.get(j, {}))):
                    quiet = False
                    break
    if quiet:
        actions = {0: self.keeper(False)}
        si = self._support_intents
        for j in range(1, len(mp)):
            if j == chaser:
                actions[j] = {'movement': self.move(j, intercept[0], intercept[1])}
            elif j in si:
                tx, ty, avoid = si[j]
                actions[j] = {'movement': self.move(j, tx, ty, avoid)}
            else:
                actions[j] = {}
        self._fast_frames += 1
    else:
        self._support_intents = {}
        actions = _merged_cycle(self, o, ball, bx, by, vx, vy, tick, score)
        self._fast_actions = dict(actions)
        self._fast_last_full = tick
        self._fast_score = score
        self._full_frames += 1
    self._fast_ct = ct
    self._fast_ball = (bx, by, vx, vy)
    return actions

def _merged_cycle(self, o, ball, bx, by, vx, vy, tick, score):
    if not self._phys:
        self._init_physics(o)
    self._B = (bx, by, vx, vy)
    self._tick = tick
    self._LT = ball.last_touch
    mine = o.my_players
    others = o.opponents
    MP = [p.position + p.velocity for p in mine]
    OP = [p.position + p.velocity for p in others]
    self._MP = MP
    self._OP = OP
    self._OPPONENTS = others
    self._OP_CD = None
    self._MINE = mine
    self._GK_CD = int(mine[0].kick_cooldown_ticks)
    self._lane_data = None
    MD = [sqrt((p[0] - bx) * (p[0] - bx) + (p[1] - by) * (p[1] - by)) for p in MP]
    self._MD = MD
    lim = self.KR + 0.01
    self._CK = tuple([MD[i] <= lim and o.can_kick(i) for i in range(len(mine))])
    self._CT = ball.controlling_team
    self._SCORE = score
    if self._cycle_score != score:
        self._cycle_score = score
        self._cycle_kicks = []
        self._cycle_until = -1
    ck = self._cycle_kicks
    if ck:
        history = [r for r in ck if 0 < tick - r[0] <= 60]
        self._cycle_kicks = history
    else:
        history = ck
    OPG = self.OPG
    eligible = bx > OPG - 28.0 and score[0] <= score[1]
    if eligible:
        packed = 0
        for q in OP:
            if q[0] > bx - 2.0 and abs(q[1] - by * 0.5) < 14.0:
                packed += 1
        eligible = packed >= 3
    if eligible:
        gw = self.GW * 0.5 + 2.0
        wall = 0
        for q in OP:
            if q[0] > OPG - 5.0 and abs(q[1]) < gw and (sqrt(q[2] * q[2] + q[3] * q[3]) < 1.0):
                wall += 1
        eligible = wall >= 4
    if eligible and tick >= self._cycle_until:
        repeats = sum((sqrt((r[1] - bx) * (r[1] - bx) + (r[2] - by) * (r[2] - by)) < 0.6 and sqrt((r[3] - vx) * (r[3] - vx) + (r[4] - vy) * (r[4] - vy)) < 2.0 for r in history))
        if repeats >= 3:
            self._cycle_until = tick + 40
            self._cycle_kicks = []
            self._cycle_interventions += 1
    self._cycle_hold_shot = eligible and tick < self._cycle_until
    actions = _V13_FIRST_TOUCH_ACT(self, o)
    if eligible:
        for i, action in actions.items():
            if action.get('kick_power', 0.0) < 0.6 or self._MINE[i].kick_cooldown_ticks != 0:
                continue
            x, y = self._touch_position(i, action.get('movement', (0.0, 0.0)))
            if sqrt((x - bx) * (x - bx) + (y - by) * (y - by)) <= self.KR - 0.02:
                self._cycle_kicks.append((tick, bx, by, vx, vy))
    return actions
MyTeam.act = _merged_act
MyTeam.version = 'v22-closebar'
_CRUISE = False
_CRUISE_TICK = True
_REUSE_CLOSE = 2
_REUSE_LEAD = 0
_REUSE_ULTRA = 8
_QUIET_WINDOW = 24
_EFF_X = 1000000000.0
_KICK_CRUISE_LEAD = 5
_CRUISE_LEAD = 5
_ULTRA_LEAD = 3
X_GSR = 1
X_GSR_MARGIN = 2
X_GSR_OFF = 2.0
X_GSR_X = 25.0
_PRE_GSR_RACE = MyTeam.race

def _opp_first(self, horizon=60):
    bx, by, vx0, vy0 = self._B
    speed = self.MS
    accel = self.ACC
    radius = self.RAD
    ops = self._OP
    for q in ops:
        if sqrt((q[0] - bx) * (q[0] - bx) + (q[1] - by) * (q[1] - by)) <= radius:
            return (0, q, bx, by)
    for i, distance, t, mm in self._RACE_TIMES:
        if i > horizon:
            break
        x = bx + vx0 * distance
        y = by + vy0 * distance
        for q in ops:
            dx = x - q[0]
            dy = y - q[1]
            sq = dx * dx + dy * dy
            if sq > mm:
                continue
            d = sqrt(sq)
            toward = (dx * q[2] + dy * q[3]) / (d if d > 0.01 else 0.01)
            delay = (speed - toward) / accel * 0.5 if speed > toward else 0.0
            td = t - delay
            if d <= speed * (td if td > 0.0 else 0.0) + radius:
                return (i, q, x, y)
    return None

def _gsr_race(self):
    chaser, target = _PRE_GSR_RACE(self)
    if not X_GSR or chaser is None:
        return (chaser, target)
    ours = self._race_arrival_tick
    bx, by, vx, vy = self._B
    if self._MD[chaser] <= self.RAD:
        return (chaser, target)
    first = _opp_first(self, 60)
    if first is None:
        return (chaser, target)
    k, q, ox, oy = first
    if k + X_GSR_MARGIN > ours or ox > X_GSR_X:
        return (chaser, target)
    gx = self.MYG
    ux, uy = norm(gx - ox, -oy * 0.7)
    tx = ox + ux * X_GSR_OFF
    ty = oy + uy * X_GSR_OFF
    tx = clip(tx, gx + 1.5, self.OPG - 1.5)
    ty = clip(ty, -self.H / 2 + 1.0, self.H / 2 - 1.0)
    return (chaser, (tx, ty))
MyTeam.race = _gsr_race
X_COVD = 1.0

# Metadata only: identifies the optimized candidate without changing its tactics.
MyTeam.version = 'v23-decision-time-lead5'

# Lead-conditional cruise research settings.
_CRUISE_LEAD=2
_CRUISE_X=0.0
MyTeam.version='v42-lead2-RESEARCH'
