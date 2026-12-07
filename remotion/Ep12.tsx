/* Ep12 "How Muslims made money 1400 years ago": one generated image per shot (F = full scene, W = whiteboard drawing),
   soft crossfades, slow camera moves, and light overlays that appear on the word they belong to.
   Shot and overlay times come from tools/build_ep12.py (remotion/ep12-shots.json). */
import React from 'react';
import {AbsoluteFill, Audio, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {loadFont as lComic} from '@remotion/google-fonts/ComicNeue';
import {loadFont as lNunito} from '@remotion/google-fonts/Nunito';
import {loadFont as lCaveat} from '@remotion/google-fonts/Caveat';
import DATA from './ep12-shots.json';

const COMIC = lComic('italic', {weights: ['700'], subsets: ['latin']}).fontFamily;
const NUN = lNunito('normal', {weights: ['800'], subsets: ['latin']}).fontFamily;
const CAV = lCaveat('normal', {weights: ['700'], subsets: ['latin']}).fontFamily;

type Item = {k: string; at: number; t?: string; x?: number; y?: number; size?: number; c?: string; rot?: number; img?: boolean;
  mark?: string | null; src?: string; s?: number; cx?: number; cy?: number; rx?: number; ry?: number};
type Shot = {img: string; t: number; move: string; bg: string; items: Item[]};
const SHOTS = DATA.shots as Shot[];
const END = DATA.end as number;

export const EP12_FPS = 30;
export const EP12_DURATION_S = END;
const FADE = 0.4;
const clampE = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
const ease = Easing.out(Easing.cubic);
const html = (t?: string) => ({__html: t ?? ''});
const DARK = '0 3px 14px rgba(0,0,0,.85), 0 0 4px #000';

/** Latest item of the given kinds that has started: a newer caption / under-line replaces the older one. */
const latest = (items: Item[], kinds: string[], t: number) =>
  items.filter((i) => kinds.indexOf(i.k) >= 0 && t >= i.at).sort((a, b) => b.at - a.at)[0];

const wipe = (t: number, at: number, d = 0.45) => {
  const k = interpolate(t, [at, at + d], [0, 1], {...clampE, easing: ease});
  return {clipPath: `inset(-20% ${100 - k * 100}% -20% -5%)`};
};

const Hand: React.FC<{i: Item; t: number}> = ({i, t}) => {
  const white = i.c === '#fff';
  return (
    <div data-k="text" style={{position: 'absolute', left: i.x, top: i.y, transform: `rotate(${i.rot ?? -2}deg)`, whiteSpace: 'nowrap',
      fontFamily: CAV, fontWeight: 700, fontSize: i.size, lineHeight: 1.1, color: i.c, textShadow: white ? DARK : 'none', ...wipe(t, i.at)}}
      dangerouslySetInnerHTML={html(i.t)} />
  );
};

const Cross: React.FC<{i: Item; t: number}> = ({i, t}) => {
  const s = i.s ?? 220;
  const L = s * 1.414;
  const a = interpolate(t, [i.at, i.at + 0.16], [L, 0], clampE);
  const b = interpolate(t, [i.at + 0.14, i.at + 0.3], [L, 0], clampE);
  if (t < i.at) return null;
  return (
    <svg data-k="icon" style={{position: 'absolute', left: i.x, top: i.y, overflow: 'visible'}} width={s} height={s}>
      <path d={`M14,14 L${s - 14},${s - 14}`} stroke="#E31B1B" strokeWidth={22} strokeLinecap="round" strokeDasharray={L} strokeDashoffset={a} />
      <path d={`M${s - 14},14 L14,${s - 14}`} stroke="#E31B1B" strokeWidth={22} strokeLinecap="round" strokeDasharray={L} strokeDashoffset={b} />
    </svg>
  );
};

const Circle: React.FC<{i: Item; t: number}> = ({i, t}) => {
  if (t < i.at) return null;
  const {cx = 0, cy = 0, rx = 100, ry = 60} = i;
  const k = interpolate(t, [i.at, i.at + 0.55], [0, 1], {...clampE, easing: ease});
  const d = `M${rx + 20 + rx * 0.1},20 C${2 * rx + 40},10 ${2 * rx + 50},${2 * ry + 30} ${rx + 20},${2 * ry + 25} C-5,${2 * ry + 20} -5,15 ${rx + 20 + rx * 0.25},25`;
  return (
    <svg data-k="icon" style={{position: 'absolute', left: cx - rx - 20, top: cy - ry - 20, overflow: 'visible'}} width={2 * rx + 40} height={2 * ry + 40}>
      <path d={d} fill="none" stroke="#E31B1B" strokeWidth={11} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - k} />
    </svg>
  );
};

/** Items drawn inside the picture (they move with the camera). */
const InImage: React.FC<{s: Shot; t: number}> = ({s, t}) => (
  <>
    {s.items.map((i, n) => {
      if (s.img[0] === 'W' && !i.img) return null;
      if (i.k === 'xx') return <Cross key={n} i={i} t={t} />;
      if (i.k === 'circ') return <Circle key={n} i={i} t={t} />;
      if (i.k === 'hw' && i.img && t >= i.at) return <Hand key={n} i={i} t={t} />;
      return null;
    })}
  </>
);

/** Items laid over the frame (captions, words under the drawing, references). */
const Over: React.FC<{s: Shot; t: number}> = ({s, t}) => {
  const top = latest(s.items, ['cap'], t);
  const bot = latest(s.items, ['capb'], t);
  const und = latest(s.items, ['under', 'quote'], t);
  const r = s.items.find((i) => i.k === 'ref' && t >= i.at);
  const fadeIn = (at: number) => interpolate(t, [at, at + 0.3], [0, 1], clampE);
  const capStyle = (at: number): React.CSSProperties => ({position: 'absolute', left: 0, right: 0, textAlign: 'center', fontFamily: COMIC,
    fontStyle: 'italic', fontWeight: 700, fontSize: 66, lineHeight: 1.15, color: '#fff', letterSpacing: 2, textShadow: DARK,
    opacity: fadeIn(at), transform: `translateY(${interpolate(t, [at, at + 0.3], [12, 0], clampE)}px)`});
  return (
    <>
      {top && <div data-k="text" style={{...capStyle(top.at), top: 40}} dangerouslySetInnerHTML={html(top.t)} />}
      {bot && <div data-k="text" style={{...capStyle(bot.at), top: 930}} dangerouslySetInnerHTML={html(bot.t)} />}
      {s.items.map((i, n) => (i.k === 'hw' && !i.img && t >= i.at ? <Hand key={n} i={i} t={t} /> : null))}
      {und && und.k === 'under' && (
        <div data-k="text" style={{position: 'absolute', left: 0, right: 0, top: 880, textAlign: 'center', fontFamily: CAV, fontWeight: 700,
          fontSize: 96, lineHeight: 1.1, ...wipe(t, und.at, 0.5)}}>
          <span style={{color: und.c, padding: und.mark ? '0 18px' : 0,
            background: und.mark ? `linear-gradient(transparent 40%,${und.mark} 40%,${und.mark} 88%,transparent 88%)` : 'none'}}
            dangerouslySetInnerHTML={html(und.t)} />
        </div>
      )}
      {und && und.k === 'quote' && (
        <div data-k="text" style={{position: 'absolute', left: 120, right: 120, top: 878, textAlign: 'center', fontFamily: COMIC, fontStyle: 'italic',
          fontWeight: 700, fontSize: 48, lineHeight: 1.15, color: '#151515', opacity: fadeIn(und.at),
          transform: `translateY(${interpolate(t, [und.at, und.at + 0.35], [14, 0], clampE)}px)`}}>
          <span dangerouslySetInnerHTML={html(und.t)} />
          <div style={{fontFamily: NUN, fontStyle: 'normal', fontWeight: 800, fontSize: 28, color: '#777', marginTop: 4}}>{und.src}</div>
        </div>
      )}
      {r && <div data-k="text" style={{position: 'absolute', right: 28, bottom: 24, opacity: fadeIn(r.at), background: 'rgba(0,0,0,.62)', color: '#fff',
        fontFamily: NUN, fontWeight: 800, fontSize: 28, padding: '6px 18px', borderRadius: 10}}>{r.t}</div>}
    </>
  );
};

const ShotView: React.FC<{s: Shot; next: number; t: number}> = ({s, next, t}) => {
  const dur = next - s.t;
  const k = Math.max(0, Math.min(1, (t - s.t) / (dur + FADE)));
  const op = s.t === 0 ? 1 : interpolate(t, [s.t, s.t + FADE], [0, 1], clampE);
  const isW = s.img[0] === 'W';
  let tf = '';
  if (s.move === 'zin') tf = `scale(${1 + (dur > 7 ? 0.13 : 0.08) * k})`;
  else if (s.move === 'zout') tf = `scale(${1.12 - 0.12 * k})`;
  else if (s.move === 'panR') tf = `scale(1.1) translateX(${3 - 6 * k}%)`;
  else if (s.move === 'panL') tf = `scale(1.1) translateX(${-3 + 6 * k}%)`;
  else if (s.move === 'panU') tf = `scale(1.1) translateY(${-3 + 6 * k}%)`;
  else tf = `scale(${(1 + 0.04 * k) * interpolate(t - s.t, [0, 0.35], [0.96, 1], {...clampE, easing: ease})})`;
  const full = !isW || s.move === 'full';
  return (
    <AbsoluteFill style={{opacity: op, background: isW ? s.bg : '#000'}}>
      <AbsoluteFill style={{transform: tf, transformOrigin: '50% 45%'}}>
        <div style={{position: 'absolute', width: 1920, height: 1080, left: full ? 0 : 192, top: full ? 0 : 10,
          transform: full ? 'none' : 'scale(.8)', transformOrigin: '0 0'}}>
          <Img src={staticFile(`ep12v/${s.img}.jpg`)} style={{width: 1920, height: 1080, display: 'block'}} />
          <InImage s={s} t={t} />
        </div>
      </AbsoluteFill>
      <Over s={s} t={t} />
    </AbsoluteFill>
  );
};

export const Ep12: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = frame / fps;
  const live: React.ReactNode[] = [];
  SHOTS.forEach((s, i) => {
    const next = i + 1 < SHOTS.length ? SHOTS[i + 1].t : END;
    if (t >= s.t && t < next + FADE) live.push(<ShotView key={s.img} s={s} next={next} t={t} />);
  });
  const sfx: number[] = [];
  for (const s of SHOTS) for (const i of s.items) if (i.k === 'xx') sfx.push(i.at);
  const fadeOut = interpolate(t, [END - 0.9, END], [1, 0], clampE);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <AbsoluteFill style={{opacity: fadeOut}}>{live}</AbsoluteFill>
      <Audio src={staticFile('ep12v/vo.mp3')} />
      {sfx.map((at, i) => (
        <Sequence key={i} from={Math.round(at * fps)} durationInFrames={Math.round(fps * 1.1)}>
          <Audio src={staticFile('ep12v/sfx/thud.wav')} volume={0.07} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
