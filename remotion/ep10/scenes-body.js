// ---------- ep10 scenes: times are the real voiceover word timings (audio/10-backbiting.words.json) ----------
// New visual language: handwriting + highlighter, sticky notes, chat bubbles, torn-paper quotes, drawn icons. No pills/boxes.
const I=(at,a,h,o={})=>({at,a,h,...o});
const q={sfx:0};
// a line of quote text laid over a blank torn-paper card (lets the quote write on line by line)
const TL=(t,y,size=54,c='#1b1b1b',x=260,w=1400)=>`<div class="lbl" data-k="text" data-over="1" style="left:${x}px;top:${y}px;width:${w}px;text-align:center;font:italic 700 ${size}px 'Comic Neue';color:${c};line-height:1.3">${t}</div>`;
const SP=h=>`<div style="height:${h}px"></div>`;
const REFT=(t,x,y)=>`<div class="lbl" data-k="text" style="left:${x}px;top:${y}px;font:800 28px Nunito;color:#8A8F98">${t}</div>`;

const SC=[
// 1 · hook
{from:0,to:12.0,zoom:.03,items:[
 I(0,'fade',PHX('group',100,130,1030,580),{idle:'zoom'}),
 I(1.2,'wipe',HL('easiest to fall into',140,800,64,'#FFE14D'),{d:.6}),
 I(3.5,'wipe',HL('hardest to notice',1000,800,64,'#FFB3C7'),{d:.6}),
 I(5.6,'pop',BUB('did u see what he posted 💀',1180,170,false,600,'Ahmed'),q),
 I(6.8,'pop',BUB('nah he actually did that??',1260,330,false,560,'Yusuf'),q),
 I(7.9,'pop',BUB('😂😂😂',1500,490,true,300),{sfx:0,idle:'bob'}),
 I(9.9,'wipe',HW("we don't even realise",1180,640,56,'#151515'),{d:.7}),
]},
// 2 · not a small thing
{from:12.0,to:21.4,items:[
 I(12.1,'slideR',H('hadi-think',1500,420,520),{sfx:0,idle:'bob'}),
 I(13.1,'wipe',MK('not a small thing',360,220,120,'#151515',-2),{d:.7}),
 I(14.0,'wipe',SCRIB(380,400,1100),{d:.6,idle:'pulse'}),
 I(15.2,'wipe',HW('Allah describes it in a way',360,470,64),{d:.8}),
 I(16.5,'wipe',HW("that's hard to forget",360,550,64,'#E31B1B'),{d:.6}),
 I(18.0,'wipe',HW('+ a punishment',360,690,64),{d:.5}),
 I(19.3,'wipe',HW('no one wants to face',820,690,64,'#E31B1B'),{d:.6}),
]},
// 3 · what counts
{from:21.4,to:38.1,zoom:.03,items:[
 I(21.5,'stamp',KW('what counts?',160,120,140,'#151515',-2)),
 I(24.3,'slideR',H('point-up',1580,540,420),{sfx:0,idle:'bob'}),
 I(25.6,'wipe',SCRIB(170,300,900),{d:.5}),
 I(27.9,'rise',TORN('"Do you know what backbiting is?"','Sahih Muslim 2589',300,330,1240,52),{idle:'glow'}),
 I(30.8,'wipe',HW('"Allah and His Messenger know best"',360,620,52,'#8A8F98'),{d:.7}),
 I(32.9,'wipe',SCRIB(360,688,700,'#8A8F98'),{d:.5}),
 I(34.1,'wipe',HW('"talking about your brother',300,720,60),{d:.6}),
 I(36.4,'wipe',HL("in a way he wouldn't like\"",300,800,64,'#FFE14D'),{d:.6}),
]},
// 4 · but what if it's true
{from:38.1,to:48.4,items:[
 I(38.2,'pop',SPEECH(160,180,1.2),{sfx:0,idle:'pulse'}),
 I(39.6,'wipe',HW('"but what if it\'s true?"',460,230,72),{d:.7}),
 I(41.6,'wipe',AR('M560,430 C560,520 520,560 460,600')),
 I(42.0,'wipe',AR('M1260,430 C1260,520 1300,560 1360,600')),
 I(43.4,'stamp',KW('TRUE',220,620,150,'#E8A92E')),
 I(44.5,'wipe',HW('= backbiting',260,820,72),{d:.5}),
 I(45.9,'stamp',KW('NOT TRUE',1100,620,150,'#E31B1B')),
 I(47.0,'wipe',HW('= slander',1100,820,72,'#E31B1B'),{d:.5}),
]},
// 5 · "I'm not lying"
{from:48.4,to:60.1,items:[
 I(48.5,'wipe',MK('think about that…',160,90,80,'#151515',-2),{d:.7}),
 I(50.4,'slideL',H('shrug-plain',180,300,560),{sfx:0,idle:'bob'}),
 I(51.9,'pop',SPEECH(700,220,1.1),q),
 I(52.6,'wipe',HW("\"I'm not lying,",980,220,76),{d:.5}),
 I(53.6,'wipe',HW("it's true!\"",1000,320,76),{d:.4}),
 I(55.0,'stamp',XX(1560,220,200),{idle:'pulse'}),
 I(55.6,'wipe',HL("that's exactly what backbiting is",700,620,72),{d:.8}),
 I(57.6,'wipe',HW('a lie would be even worse',760,760,56,'#E31B1B'),{d:.7}),
]},
// 6 · not just words
{from:60.1,to:72.1,items:[
 I(60.2,'wipe',MK('not just words',160,100,90,'#151515',-2),{d:.6}),
 I(61.9,'drop',NOTE('📸<br>screenshot',160,300,-6,'#FFE97A'),q),
 I(64.0,'drop',NOTE('🎙️<br>voice note',540,320,4,'#B8F0C6'),q),
 I(65.1,'drop',NOTE('💬<br>comment',920,300,-3,'#FFB3C7'),q),
 I(66.3,'drop',NOTE('🎭<br>copying him',1300,320,5,'#BFE0FF'),{sfx:0,idle:'bob'}),
 I(68.3,'wipe',HW('to make everyone laugh',1300,640,48,'#8A8F98'),{d:.5}),
 I(69.8,'wipe',HL("if he'd hate it, it counts",520,760,80,'#FFE14D'),{d:.8,idle:'pulse'}),
]},
// 7 · the Quran (quiet)
{from:72.1,to:82.3,zoom:.025,quiet:1,items:[
 I(72.3,'wipe',HW('look at how Allah describes it…',260,80,60,'#8A8F98'),{d:.8}),
 I(75.3,'rise',TORN(SP(300),'Surah al-Hujurat 49:12',260,180,1400,54,'QURAN'),{...q,idle:'glow'}),
 I(75.6,'fade',TL('"Do not backbite each other.',300,52),q),
 I(77.6,'fade',TL('Would one of you like to eat',375,52),q),
 I(78.7,'fade',TL('the flesh of his brother when dead?',445,52),q),
 I(80.8,'fade',TL('You would detest it."',520,52,'#E31B1B'),q),
]},
// 8 · He could have just said haram
{from:82.3,to:92.1,items:[
 I(82.4,'wipe',HW('Allah could have just said:',160,140,64),{d:.7}),
 I(83.9,'stamp',KW('HARAM.',220,240,170,'#9AA0A6')),
 I(84.6,'wipe',SCRIB(200,430,700,'#151515'),{d:.5}),
 I(85.3,'wipe',HW('but He compared it to',160,520,64),{d:.6}),
 I(86.4,'wipe',HL("eating your dead brother's flesh",160,610,72,'#FFB3C7','#E31B1B'),{d:.8}),
 I(88.4,'slideR',H('sad',1300,280,560),{sfx:0,idle:'bob'}),
 I(89.2,'wipe',HW("he isn't there to defend himself",900,860,60),{d:.8}),
]},
// 9 · consequences · 1
{from:92.1,to:97.1,zoom:.04,items:[
 I(92.2,'stamp',KW('the consequences',220,280,140,'#151515',-2)),
 I(94.5,'drop',KW('1',260,520,220,'#E31B1B'),{idle:'pulse'}),
 I(95.2,'wipe',HW('you hand over',480,560,80),{d:.5}),
 I(95.9,'wipe',HL('your good deeds',480,660,80),{d:.5}),
]},
// 10 · the bankrupt
{from:97.1,to:116.5,zoom:.03,items:[
 I(97.2,'fade',PHX('scale',110,140,960,580),{idle:'zoom'}),
 I(97.6,'fade',REFT('Sahih Muslim 2581',1170,700),q),
 I(99.3,'wipe',HW('"do you know who the bankrupt is?"',1170,160,52),{d:.7}),
 I(100.2,'wipe',CIRC(1695,195,110,40),{d:.4}),
 I(102.6,'wipe',HW('"someone with no money"',1170,230,44,'#8A8F98'),{d:.5}),
 I(105.3,'wipe',HW('the real bankrupt comes with:',1170,295,44,'#151515'),{d:.6}),
 I(107.6,'pop',HW('Day of Judgement',1170,780,44,'#9A7B4F'),q),
 I(109.0,'wipe',HW('✓ prayer',1200,380,60,'#1FA34A'),{d:.3}),
 I(109.9,'wipe',HW('✓ fasting',1200,460,60,'#1FA34A'),{d:.3}),
 I(110.8,'wipe',HW('✓ zakah',1200,540,60,'#1FA34A'),{d:.3}),
 I(112.0,'wipe',HW('✕ insulted',1520,380,60,'#E31B1B'),{d:.3}),
 I(113.8,'wipe',HW('✕ slandered',1520,460,60,'#E31B1B'),{d:.3}),
 I(115.1,'wipe',HW('✕ harmed',1520,540,60,'#E31B1B'),{d:.3,idle:'pulse'}),
]},
// 11 · deeds handed over
{from:116.5,to:125.3,items:[
 I(116.6,'fade',SCALE(160,180,16),q),
 I(116.9,'wipe',HW('your good deeds',140,620,56,'#E8A92E'),{d:.5}),
 I(117.7,'wipe',AR('M190,120 C500,10 1000,60 1260,380','#E8A92E',10),{d:.8}),
 I(118.0,'slideR',H('stand',1300,340,420),{sfx:0,idle:'bob'}),
 I(118.2,'wipe',HW('→ to them',1100,760,52),{d:.4}),
 I(119.8,'wipe',HW('run out?',160,860,56,'#E31B1B'),{d:.4}),
 I(120.8,'wipe',HW('their sins → onto you',420,860,56,'#E31B1B'),{d:.6}),
 I(123.5,'stamp',HW('then into the Fire',1100,880,64,'#E31B1B'),{idle:'pulse'}),
]},
// 12 · gone
{from:125.3,to:132.9,zoom:.03,items:[
 I(125.4,'wipe',HW('years of prayer',220,260,72),{d:.5}),
 I(127.4,'wipe',HW('every Ramadan',220,370,72),{d:.5}),
 I(129.5,'wipe',AR('M720,330 C860,260 980,260 1100,330','#151515',8)),
 I(130.2,'stamp',KW('GONE',1140,250,170,'#E31B1B'),{idle:'pulse'}),
 I(130.9,'slideR',H('sad',760,520,420),{sfx:0,idle:'bob'}),
 I(131.4,'wipe',HW('to the people you talked about',1080,560,52),{d:.6}),
]},
// 13 · the Miraj
{from:132.9,to:144.4,zoom:.04,items:[
 I(133.0,'drop',KW('2',160,120,220,'#E31B1B')),
 I(133.4,'fade',PHX('starry',380,150,1060,600),{idle:'zoom'}),
 I(135.2,'wipe',HW('the night of the Miraj',420,800,64),{d:.6}),
 I(136.6,'wipe',HW('"when I was taken up…"',1060,810,52,'#8A8F98'),{d:.6}),
 I(138.8,'wipe',HW('I passed by people…',1500,200,44,'#8A8F98'),{d:.5}),
 I(140.1,'wipe',HW('nails of copper',1500,300,56,'#B87333'),{d:.5,idle:'glow'}),
 I(141.8,'wipe',HW('scratching their',1500,400,48),{d:.4}),
 I(142.7,'wipe',HW('own faces & chests',1500,460,48),{d:.4}),
]},
// 14 · who are these, Jibreel
{from:144.4,to:152.4,zoom:.03,items:[
 I(144.5,'rise',TORN(SP(280),'Sunan Abi Dawud 4878 · graded sahih',300,200,1320,56),{...q,idle:'glow'}),
 I(145.3,'fade',TL('"Who are these, Jibreel?"',270,56,'#1b1b1b',300,1320),q),
 I(148.3,'fade',TL('"Those who ate the flesh of people',380,56,'#1b1b1b',300,1320),q),
 I(150.9,'fade',TL('and attacked their honour."',450,56,'#E31B1B',300,1320),q),
]},
// 15 · the same face
{from:152.4,to:157.2,zoom:.03,items:[
 I(152.5,'wipe',HW('the same face they used',300,260,104),{d:.7}),
 I(153.8,'wipe',HW('to talk about others…',300,400,104),{d:.7}),
 I(155.1,'wipe',HL('they tear it apart themselves',300,580,110,'#FFB3C7','#E31B1B'),{d:.8,idle:'glow'}),
]},
// 16 · one word
{from:157.2,to:166.0,zoom:.03,items:[
 I(157.3,'drop',KW('3',160,120,220,'#E31B1B')),
 I(158.5,'pop',SPEECH(420,220,1.4),{sfx:0,idle:'pulse'}),
 I(158.7,'wipe',HW('one word',780,240,90),{d:.4}),
 I(159.4,'wipe',HW('can be enough',780,350,64),{d:.5}),
 I(160.5,'fade',REFT('Sahih al-Bukhari 6478',1450,960),q),
 I(162.3,'wipe',HW('without thinking…',780,440,56,'#8A8F98'),{d:.5}),
 I(164.9,'wipe',AR('M900,560 C900,650 900,700 900,760','#E31B1B',12),{d:.5}),
 I(165.6,'stamp',KW('THE FIRE',700,760,150,'#E31B1B'),{idle:'pulse'}),
]},
// 17 · what their tongues harvested
{from:166.0,to:173.1,zoom:.03,items:[
 I(166.2,'wipe',HW('and he asked…',260,100,56,'#8A8F98'),{d:.5}),
 I(167.4,'rise',TORN(SP(220),"Jami' at-Tirmidhi 2616 · sahih",260,220,1400,54),{...q,idle:'glow'}),
 I(167.9,'fade',TL('"Will people be thrown on their faces into the Fire',290,50),q),
 I(170.1,'fade',TL('for anything other than what their',360,50),q),
 I(171.7,'fade',TL('tongues harvested?"',430,56,'#E31B1B'),q),
]},
// 18 · one sentence
{from:173.1,to:176.4,zoom:.05,items:[
 I(173.2,'stamp',KW('ONE SENTENCE.',260,380,170,'#151515',-2)),
 I(174.6,'wipe',SCRIB(300,600,1300),{d:.5,idle:'pulse'}),
]},
// 19 · what to do: stop it
{from:176.4,to:183.8,items:[
 I(176.5,'wipe',MK('what do you do?',160,100,90,'#151515',-2),{d:.6}),
 I(178.0,'slideL',H('stop',200,300,640),{sfx:0,idle:'bob'}),
 I(178.9,'wipe',HW('stop it the moment it starts',860,240,60),{d:.7}),
 I(179.6,'pop',BUB('…did u hear what he did',860,370,false,700,'Group chat'),q),
 I(180.4,'wipe',HW('change the subject',880,780,76,'#1FA34A'),{d:.5}),
 I(182.3,'pop',BUB("let's not talk about him 🤝",1060,560,true,700),{sfx:0,idle:'pulse'}),
]},
// 20 · defend him
{from:183.8,to:193.1,items:[
 I(183.9,'wipe',HL("defend the one who isn't there",160,120,72,'#B8F0C6'),{d:.8}),
 I(186.2,'pop',SHIELDI(220,400,1.8),{sfx:0,idle:'pulse'}),
 I(186.6,'rise',TORN(SP(230),"Jami' at-Tirmidhi 1931 · sahih",680,380,1080,52),{...q,idle:'glow'}),
 I(187.4,'fade',TL('"Whoever protects his brother\'s honour,',450,52,'#1b1b1b',680,1080),q),
 I(189.6,'fade',TL('Allah protects his face from the Fire',520,52,'#1FA34A',680,1080),q),
 I(191.8,'fade',TL('on the Day of Judgement."',590,52,'#1b1b1b',680,1080),q),
]},
// 21 · don't give up (ayah, quiet)
{from:193.1,to:205.9,zoom:.025,items:[
 I(193.2,'wipe',HW('already done it?',160,120,72),{d:.5}),
 I(194.6,'fade',HW('(almost all of us have)',640,135,48,'#8A8F98'),q),
 I(196.1,'wipe',HL("don't give up",160,230,80,'#FFE14D'),{d:.5}),
 I(197.9,'rise',TORN(SP(220),'Surah al-Hujurat 49:12',360,420,1200,54,'QURAN'),{...q,idle:'glow'}),
 I(199.2,'fade',HW('the same ayah',700,250,48,'#8A8F98'),q),
 I(200.8,'fade',TL('"And fear Allah.',540,54,'#1b1b1b',360,1200),q),
 I(202.2,'fade',TL('Indeed, Allah is Accepting of repentance',615,54,'#1b1b1b',360,1200),q),
 I(204.2,'fade',TL('and Merciful."',685,54,'#1FA34A',360,1200),q),
 I(204.8,'pop',HEART(1600,250,1.2,'#1FA34A'),{sfx:0,idle:'pulse'}),
]},
// 22 · tawbah
{from:205.9,to:213.8,zoom:.04,items:[
 I(206.0,'fade',PHX('dua',110,120,1100,640),{idle:'zoom'}),
 I(206.2,'wipe',HW('1. make tawbah',1290,200,64,'#1FA34A'),{d:.5}),
 I(207.1,'wipe',HW('2. ask Allah to forgive you',1290,320,54,'#1FA34A'),{d:.6}),
 I(208.8,'wipe',HW('3. say something good',1290,440,60,'#1FA34A'),{d:.5}),
 I(211.7,'wipe',SCRIB(1290,590,560,'#1FA34A'),{d:.5}),
 I(210.3,'wipe',HW('about him, in the same places',1290,520,46,'#151515'),{d:.6,idle:'glow'}),
]},
];
const TMAP=[[0,0],[1000,1000]];const VO_PARTS=[['vo.mp3',0]];const VO_TOTAL=213.0;
