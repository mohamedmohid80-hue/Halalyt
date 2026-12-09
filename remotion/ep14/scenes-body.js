// ---------- ep14 scenes: times are the real voiceover word timings (audio/14-be-different-ramadan.words.json) ----------
const I=(at,a,h,o={})=>({at,a,h,...o});
const q={sfx:0};
const TL=(t,y,size=54,c='#1b1b1b',x=330,w=1260)=>`<div class="lbl" data-k="text" data-over="1" style="left:${x}px;top:${y}px;width:${w}px;text-align:center;font:italic 700 ${size}px 'Comic Neue';color:${c};line-height:1.3;white-space:normal">${t}</div>`;
const SP=h=>`<div style="height:${h}px"></div>`;
const PIC=(n,x,y,w,h,full=0)=>`<div class="photo" data-k="photo" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:url(${A}img/${n}.png);${full?'border:0;border-radius:0;box-shadow:none':''}"></div>`;
const END=t=>`<div class="lbl" data-k="text" style="left:0;width:1920px;top:860px;text-align:center;font:italic 700 96px 'Comic Neue';color:#fff;text-transform:uppercase;text-shadow:0 4px 18px rgba(0,0,0,.85),0 0 4px #000">${t}</div>`;
const SC=[
// 1
{from:0,to:6.99,zoom:0.04,items:[
 I(0.05,'fade',PIC(1,110,130,1050,590),{idle:'zoom'}),
 I(1.92,'wipe',CIRC(640,415,40,38,'#1FA34A'),{d:.5,idle:'pulse'}),
 I(1.92,'wipe',HW('~8 weeks',1250,200,120,'#1FA34A',-3),{d:.6}),
 I(3.64,'wipe',HW('Ramadan 2027',1250,350,84),{d:.6}),
 I(5.14,'fade',HW('(around 8 Feb · moon sighting)',1250,465,44,'#8A8F98'),{sfx:0}),
]},
// 2
{from:6.99,to:12.85,zoom:0,items:[
 I(7.14,'wipe',MK('day 1',160,120,110,'#1FA34A',-3),{d:.5}),
 I(8.00,'slideR',H('read-book',1250,260,640),{sfx:0,idle:'bob'}),
 I(8.90,'wipe',HW('✓ every prayer',220,330,80,'#1FA34A'),{d:.5}),
 I(10.36,'wipe',HW('✓ Quran',220,450,80,'#1FA34A'),{d:.4}),
 I(11.50,'wipe',HW('✓ phone away',220,570,80,'#1FA34A'),{d:.5}),
]},
// 3
{from:12.85,to:15.25,zoom:0,items:[
 I(13.00,'wipe',MK('week 2',160,120,110,'#E8A92E',-3),{d:.5}),
 I(13.00,'fade',HW('✓ every prayer',220,330,80,'#9AA0A6'),{sfx:0}),
 I(13.00,'fade',HW('✓ Quran',220,450,80,'#9AA0A6'),{sfx:0}),
 I(13.52,'slideR',H('sit-phone',1250,300,600),{sfx:0,idle:'bob'}),
 I(14.48,'stamp',XX(200,330,90),{}),
 I(14.88,'stamp',XX(200,450,90),{sfx:0}),
]},
// 4
{from:15.25,to:19.25,zoom:0.05,items:[
 I(15.40,'fade',PIC(2,110,120,1100,620),{idle:'zoom'}),
 I(16.94,'stamp',KW('back to square one',1150,800,70,'#E31B1B',-2),{sfx:0}),
]},
// 5
{from:19.25,to:23.73,zoom:0,items:[
 I(19.40,'wipe',MK('the point?',160,90,90,'#151515',-2),{d:.5}),
 I(21.08,'wipe',HW('30 days of being different',220,280,90),{d:.8}),
 I(21.86,'wipe',AR('M700,460 C900,560 1100,560 1300,460','#151515',8),{}),
 I(23.16,'wipe',HW('then going back?',1150,520,80,'#E31B1B'),{d:.5}),
 I(23.46,'stamp',XX(1600,640,140),{idle:'pulse'}),
]},
// 6
{from:23.73,to:34.39,zoom:0.03,items:[
 I(23.88,'wipe',HW('why do we fast?',160,90,76),{d:.6}),
 I(27.74,'rise',TORN(SP(267),"Surah al-Baqarah 2:183",260,240,1400,54,'QURAN'),{sfx:0}),
 I(27.74,'fade',TL("\"Decreed upon you is fasting",335,54,'#1b1b1b',330,1260),{sfx:0}),
 I(29.74,'fade',TL("as it was decreed upon those before you,",409,54,'#1b1b1b',330,1260),{sfx:0}),
 I(32.08,'fade',TL("that you may become righteous.\"",483,54,'#1E7B4F',330,1260),{sfx:0}),
]},
// 7
{from:34.39,to:40.61,zoom:0,items:[
 I(34.54,'stamp',KW('become',300,200,200,'#151515',-2),{}),
 I(35.04,'wipe',SCRIB(320,450,780,'#1FA34A'),{d:.5,idle:'pulse'}),
 I(37.74,'slideR',H('point-up',1350,300,620),{sfx:0,idle:'bob'}),
 I(38.78,'wipe',HL('change that stays',320,600,100,'#B8F0C6'),{d:.6}),
]},
// 8
{from:40.61,to:49.41,zoom:0.03,items:[
 I(40.76,'wipe',HW("it doesn't start on night 1",160,90,70),{d:.7}),
 I(43.88,'rise',TORN(SP(267),"Surah ar-Ra'd 13:11",260,260,1400,54,'QURAN'),{sfx:0}),
 I(45.18,'fade',TL("\"Indeed, Allah will not change",355,54,'#1b1b1b',330,1260),{sfx:0}),
 I(46.46,'fade',TL("the condition of a people",429,54,'#1b1b1b',330,1260),{sfx:0}),
 I(47.48,'fade',TL("until they change what is in themselves.\"",503,54,'#1E7B4F',330,1260),{sfx:0}),
]},
// 9
{from:49.41,to:60.83,zoom:0,items:[
 I(49.56,'wipe',HW('come out different',1140,200,80,'#1FA34A'),{d:.6}),
 I(53.94,'wipe',HW('start before',200,180,110,'#1FA34A',-3),{d:.5}),
 I(54.96,'wipe',AR('M700,270 C860,210 1000,210 1110,260','#1FA34A',8),{}),
 I(55.94,'wipe',HW('wait for the moon…',200,560,90,'#E31B1B'),{d:.6}),
 I(58.32,'slideR',H('sleep',1200,520,420),{sfx:0,idle:'bob'}),
 I(60.06,'pop',HW('missed suhoor',1080,470,60,'#8A8F98',-4),{sfx:0}),
]},
// 10
{from:60.83,to:64.63,zoom:0,items:[
 I(60.98,'stamp',KW('START NOW.',260,280,200,'#1FA34A',-2),{idle:'pulse'}),
 I(62.22,'wipe',HW('not everything,',300,620,84),{d:.5}),
 I(63.36,'wipe',HW('just something',820,620,84,'#1FA34A'),{d:.5}),
]},
// 11
{from:64.63,to:74.11,zoom:0,items:[
 I(64.78,'wipe',MK('one thing to LEAVE',160,90,90,'#E31B1B',-2),{d:.6}),
 I(68.32,'slideR',H('hadi-think',1660,620,420),{sfx:0,idle:'bob'}),
 I(69.46,'pop',NOTE('🎧<br>music',160,300,-6,'#FFB3C7'),{sfx:0}),
 I(70.48,'pop',NOTE('🤥<br>lying',540,320,4,'#FFB3C7'),{sfx:0}),
 I(71.78,'pop',NOTE('👀<br>what you look at',920,300,-3,'#FFB3C7'),{sfx:0}),
 I(72.84,'pop',NOTE('🗣️<br>how you talk to parents',1300,320,5,'#FFB3C7',330,44),{sfx:0}),
]},
// 12
{from:74.11,to:81.89,zoom:0,items:[
 I(74.26,'wipe',MK('one thing to BUILD',160,90,90,'#1FA34A',-2),{d:.6}),
 I(76.80,'pop',NOTE('🕌<br>pray on time',300,320,-5,'#B8F0C6'),{sfx:0}),
 I(78.40,'pop',NOTE('📖<br>a page of Quran',760,300,3,'#B8F0C6'),{sfx:0}),
 I(79.96,'pop',NOTE('📿<br>dhikr after Fajr',1220,320,-4,'#B8F0C6'),{sfx:0}),
]},
// 13
{from:81.89,to:89.05,zoom:0,items:[
 I(82.04,'wipe',HW('1 to leave',260,240,110,'#E31B1B',-3),{d:.5}),
 I(83.32,'wipe',HW('1 to build',900,240,110,'#1FA34A',-3),{d:.5}),
 I(84.84,'wipe',HL('start THIS week',260,520,110,'#FFE14D'),{d:.6}),
 I(86.20,'slideR',H('run',1450,460,500),{sfx:0,idle:'bob'}),
 I(87.86,'wipe',HW('already moving →',300,760,80,'#1FA34A'),{d:.6}),
]},
// 14
{from:89.05,to:100.41,zoom:0.03,items:[
 I(89.20,'wipe',HW('not just about food',160,90,80),{d:.6}),
 I(90.72,'stamp',XX(780,90,100),{}),
 I(91.56,'rise',TORN(SP(232),"Sahih al-Bukhari 1903",260,260,1400,54,''),{sfx:0}),
 I(94.28,'fade',TL("\"Whoever does not give up forged speech",320,54,'#1b1b1b',330,1260),{sfx:0}),
 I(97.32,'fade',TL("and evil actions, Allah is not in need",394,54,'#1b1b1b',330,1260),{sfx:0}),
 I(98.98,'fade',TL("of his leaving his food and drink.\"",468,54,'#1b1b1b',330,1260),{sfx:0}),
]},
// 15
{from:100.41,to:109.09,zoom:0,items:[
 I(100.56,'wipe',HW('hungry all day',200,140,90),{d:.6}),
 I(102.66,'wipe',HW('≠ the point',760,140,90,'#E31B1B'),{d:.5}),
 I(105.66,'pop',HW('👅 tongue',220,400,80),{sfx:0}),
 I(106.40,'pop',HW('👀 eyes',720,400,80),{sfx:0}),
 I(107.24,'pop',HW('📱 phone',1160,400,80),{sfx:0}),
 I(108.44,'pop',HEART(820,620,1.6),{sfx:0,idle:'pulse'}),
 I(108.44,'wipe',HW('heart',1060,680,90,'#E31B1B'),{d:.4}),
]},
// 16
{from:109.09,to:120.35,zoom:0.05,items:[
 I(109.24,'fade',PIC(3,90,150,960,540),{idle:'zoom'}),
 I(109.90,'wipe',HW('the best chance all year',110,720,64),{d:.7}),
 I(115.24,'wipe',HW('gates of Paradise: open',1150,200,60,'#1FA34A'),{d:.6}),
 I(117.18,'wipe',HW('gates of the Fire: closed',1150,320,60,'#E31B1B'),{d:.6}),
 I(118.90,'wipe',HW('devils: chained',1150,440,60,'#151515'),{d:.5}),
 I(118.90,'fade',REF('Sahih al-Bukhari 1899 · Sahih Muslim 1079',1150,960),{sfx:0}),
]},
// 17
{from:120.35,to:128.29,zoom:0,items:[
 I(120.50,'wipe',HW('excuses',300,200,100,'#9AA0A6'),{d:.5}),
 I(122.74,'stamp',XX(330,170,200),{}),
 I(124.06,'slideR',H('hadi-think',1300,300,620),{sfx:0,idle:'bob'}),
 I(126.18,'wipe',HW('just you',300,500,110,'#151515'),{d:.5}),
 I(127.20,'wipe',HW('+ your choices',300,650,90,'#1FA34A'),{d:.6}),
]},
// 18
{from:128.29,to:138.49,zoom:0.03,items:[
 I(128.44,'wipe',HW("look what's on offer",160,80,70),{d:.6}),
 I(130.08,'rise',TORN(SP(290),"Sahih al-Bukhari 38",260,190,1400,52,''),{sfx:0}),
 I(131.22,'fade',TL("\"Whoever observes fasts during Ramadan",250,52,'#1b1b1b',330,1260),{sfx:0}),
 I(132.32,'fade',TL("out of sincere faith, and hoping to attain",320,52,'#1b1b1b',330,1260),{sfx:0}),
 I(133.04,'fade',TL("Allah's rewards, then all his past sins",390,52,'#1E7B4F',330,1260),{sfx:0}),
 I(135.88,'fade',TL("will be forgiven.\"",460,52,'#1E7B4F',330,1260),{sfx:0}),
 I(137.64,'stamp',KW('ALL of them.',700,830,110,'#1FA34A',-2),{idle:'pulse'}),
]},
// 19
{from:138.49,to:148.09,zoom:0.03,items:[
 I(138.64,'rise',TORN(SP(232),"Jami' at-Tirmidhi 3545 \u00b7 hasan sahih",260,160,1400,54,''),{sfx:0}),
 I(139.16,'fade',TL("\"\u2026may a man upon whom Ramadan",220,54,'#1b1b1b',330,1260),{sfx:0}),
 I(140.38,'fade',TL("enters and then passes, before he",294,54,'#1b1b1b',330,1260),{sfx:0}),
 I(143.08,'fade',TL("is forgiven, be humiliated.\"",368,54,'#E31B1B',330,1260),{sfx:0}),
 I(144.52,'wipe',HW('the whole month…',360,720,76,'#E31B1B'),{d:.6}),
 I(146.64,'wipe',HW('and still the same?',860,800,76,'#E31B1B'),{d:.6}),
]},
// 20
{from:148.09,to:155.09,zoom:0,items:[
 I(148.24,'pop',SPEECH(160,180,1.3),{sfx:0,idle:'pulse'}),
 I(149.56,'wipe',HW('"I\'ve messed up too much"',480,220,76),{d:.7}),
 I(149.56,'slideR',H('sad',1350,300,560),{sfx:0,idle:'bob'}),
 I(151.06,'wipe',HW('"I\'m not that kind of person"',480,330,64,'#8A8F98'),{d:.7}),
 I(152.88,'wipe',HL('this month is for YOU',300,700,100,'#B8F0C6'),{d:.7}),
]},
// 21
{from:155.09,to:165.05,zoom:0.03,items:[
 I(155.24,'rise',TORN(SP(341),"Surah az-Zumar 39:53",260,220,1400,54,'QURAN'),{sfx:0}),
 I(156.36,'fade',TL("\"O My servants who have transgressed",315,54,'#1b1b1b',330,1260),{sfx:0}),
 I(158.12,'fade',TL("against themselves, do not despair",389,54,'#1b1b1b',330,1260),{sfx:0}),
 I(160.70,'fade',TL("of the mercy of Allah. Indeed,",463,54,'#1b1b1b',330,1260),{sfx:0}),
 I(162.90,'fade',TL("Allah forgives all sins.\"",537,54,'#1E7B4F',330,1260),{sfx:0}),
 I(163.02,'pop',HEART(1620,110,1.1,'#1FA34A'),{sfx:0,idle:'pulse'}),
]},
// 22
{from:165.05,to:171.61,zoom:0,items:[
 I(166.06,'wipe',HW('last Ramadan',220,220,90,'#9AA0A6'),{d:.5}),
 I(167.90,'wipe',HW('this year',220,360,90,'#9AA0A6'),{d:.4}),
 I(169.16,'wipe',SCRIB(200,280,520,'#9AA0A6'),{d:.4}),
 I(169.46,'wipe',SCRIB(200,420,380,'#9AA0A6'),{d:.4}),
 I(170.76,'stamp',KW('the next one.',760,560,150,'#1FA34A',-2),{idle:'pulse'}),
]},
// 23
{from:171.61,to:180.69,zoom:0.03,items:[
 I(171.76,'wipe',HW("after Eid, don't let go",160,100,80),{d:.7}),
 I(174.72,'rise',TORN(SP(232),"Sahih al-Bukhari 6464",260,300,1400,54,''),{sfx:0}),
 I(175.86,'fade',TL("\"The most beloved deed to Allah",360,54,'#1b1b1b',330,1260),{sfx:0}),
 I(178.32,'fade',TL("is the most regular and constant",434,54,'#1E7B4F',330,1260),{sfx:0}),
 I(179.44,'fade',TL("even if it were little.\"",508,54,'#1b1b1b',330,1260),{sfx:0}),
]},
// 24
{from:180.69,to:187.79,zoom:0,items:[
 I(180.84,'pop',NOTE('✓ keep the habit',300,240,-4,'#B8F0C6',380,54),{sfx:0}),
 I(182.72,'pop',NOTE('✕ stay away from the sin',860,260,4,'#FFB3C7',380,50),{sfx:0}),
 I(185.18,'wipe',HL("that's how you know it worked",300,740,90,'#FFE14D'),{d:.8}),
 I(186.30,'slideR',H('celebrate',1500,360,540),{sfx:0,idle:'bob'}),
]},
// 25
{from:187.79,to:199.54,zoom:0.08,items:[
 I(187.94,'fade',PIC(4,0,0,1920,1080,1),{}),
 I(189.86,'pop',END('START CHANGING NOW'),{out:193.50}),
 I(193.60,'pop',END('BE DIFFERENT THIS RAMADAN'),{sfx:0}),
]},
];
const TMAP=[[0,0],[1000,1000]];const VO_PARTS=[['vo.mp3',0]];const VO_TOTAL=198.74;
