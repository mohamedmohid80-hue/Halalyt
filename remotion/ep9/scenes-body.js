// ---------- ep9 scenes: times are the real voiceover word timings (audio/09-sports-edits.words.json) ----------
const lerp=(t,a,b,v0,v1)=>t<=a?v0:t>=b?v1:v0+(v1-v0)*(1-Math.pow(1-(t-a)/(b-a),3));
const I=(at,a,h,o={})=>({at,a,h,...o});
const q={sfx:0};
const fmt=n=>Math.round(n).toLocaleString('en-US');
const IMGF=(f,x,y,w,h)=>`<div class="photo" data-k="photo" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:url(${A}img/${f}.jpg)"></div>`;
const MARK=(x)=>`<div class="a" data-k="icon" data-over="1" style="left:${x}px;top:260px;width:8px;height:300px;background:#E31B1B"></div>`;
const PLAYHEAD=(t,a,b)=>`<div class="a" data-k="bg" style="left:${160+((t-a)%3)/3*1600}px;top:250px;width:6px;height:320px;background:#151515"></div>`;

const SC=[
// 1 · hook
{from:0,to:7.28,zoom:.04,items:[
 I(0,'fade',IMGF('1-editing',110,140,900,560),{idle:'zoom'}),
 I(2.94,'pop',cloud('haram?',1150,180,360,220,60)),
 I(3.6,'slideR',H('hadi-think',1400,470,470),{sfx:0,idle:'bob'}),
 I(5.5,'pop',P('or any edits?',1090,440,'#151515',48),q),
]},
// 2 · two things
{from:7.28,to:13.0,items:[
 I(7.3,'wipe',L('no straight answer…',160,120,64,'#151515')),
 I(9.4,'wipe',AR('M600,250 C700,330 820,330 900,260')),
 I(9.8,'pop',Y('2 things to look out for',940,200,56),q),
 I(10.5,'pop',BOX('1 · MUSIC',300,480,80),{sfx:0,idle:'pulse'}),
 I(11.2,'pop',BOX('2 · VISUALS',1180,480,80),{sfx:0,idle:'pulse'}),
 I(11.6,'slideL',H('point-up',820,620,380),{sfx:0,idle:'bob'}),
]},
// 3 · the beat
{from:13.0,to:26.8,items:[
 I(13.0,'pop',N(1,60,86),q),I(13.2,'pop',Y('The music',130,80,56),q),
 I(14.7,'wipe',TRACK(160,280,1600),{d:.8}),I(14.7,'wipe',L('video',60,310,44,'#151515')),
 I(15.4,'wipe',WAVE(170,440,1580),{d:.8}),I(15.4,'wipe',L('beat',60,460,44,'#2F80ED')),
 I(17.46,'pop',P('phonk',160,660,'#151515',44),q),I(18.3,'pop',P('drill',420,660,'#151515',44),q),I(19.1,'pop',P('remixes',640,660,'#151515',44),q),I(19.9,'pop',P('sped up',940,660,'#151515',44),q),
 ...[0,1,2,3,4].map(i=>I(21.3+i*0.25,'drop',MARK(420+i*300),q)),
 I(21.8,'wipe',L('beat = where the transitions hit',160,800,56)),
 I(16.0,'fade',t=>PLAYHEAD(t,16.0,26.8)),
 I(23.74,'pop',P('picked first',1320,800,'#E8A92E',48),{sfx:0,idle:'pulse'}),
 I(25.2,'pop',L('music first',1320,880,44,'#151515'),q),
]},
// 4 · the hadith
{from:26.8,to:43.22,zoom:.03,items:[
 I(26.9,'stamp',ST('THE PROBLEM',110,80,'#E31B1B',-4,56)),
 I(28.5,'pop',L('where most edits go wrong',640,95,52,'#151515'),q),
 I(30.64,'rise',CARD('"From among my followers there will be some people who will consider illegal sexual intercourse, the wearing of silk, the drinking of alcoholic drinks and the use of <span style=color:#E31B1B>musical instruments</span>, as lawful."',210,220,1500,46),{idle:'glow'}),
 I(31.2,'slideR',H('explain',1500,640,380),{sfx:0,idle:'bob'}),
 I(33.4,'fade',REF('Sahih al-Bukhari 5590',220,720)),
 I(36.0,'pop',L('zina',220,820,52),q),I(37.4,'pop',L('silk',420,820,52),q),I(38.5,'pop',L('alcohol',600,820,52),q),I(40.0,'pop',L('instruments',860,820,52),{sfx:0,idle:'pulse'}),
 I(41.6,'pop',P('as lawful',1180,815,'#E31B1B',40),q),
]},
// 5 · same list, the scholars
{from:43.22,to:63.78,items:[
 I(43.3,'pop',Y('the same list',110,80,56),q),
 I(44.4,'pop',BOX('zina',160,240,56),q),I(45.0,'pop',BOX('silk',520,240,56),q),I(45.6,'pop',BOX('alcohol',860,240,56),q),I(46.4,'pop',BOX('instruments',1270,240,56),{sfx:0,idle:'pulse'}),
 I(47.0,'wipe',`<div class="a" data-k="bg" style="left:1262px;top:372px;width:380px;height:12px;background:#E31B1B;border-radius:6px"></div>`),
 I(49.3,'pop',L('because of this hadith & others',700,95,48,'#151515'),q),
 I(50.66,'wipe',L('majority of scholars',160,460,60,'#151515')),
 I(51.6,'pop',P('Hanafi',160,560,'#1E7B4F',44),q),I(52.1,'pop',P('Maliki',420,560,'#1E7B4F',44),q),I(52.6,'pop',P('Shafi’i',680,560,'#1E7B4F',44),q),I(53.1,'pop',P('Hanbali',960,560,'#1E7B4F',44),q),
 I(54.6,'stamp',ST('NOT ALLOWED',1320,540,'#E31B1B',-6,56)),
 I(57.14,'pop',P('some scholars differ',160,760,'#9AA0A6',40),q),
 I(59.2,'pop',L('(the difference exists)',160,850,40,'#9AA0A6'),q),
 I(60.96,'wipe',L('but most are clear',760,770,56,'#151515'),{idle:'pulse'}),
]},
// 6 · lyrics
{from:63.78,to:73.18,items:[
 I(63.8,'pop',Y('not only the beat',110,80,56),q),
 I(65.58,'rise',PHONE(260,200,LYRICS),{idle:'glow'}),I(66.4,'wipe',L('lyrics',300,800,60,'#151515')),
 I(68.4,'pop',L('things a Muslim',1060,240,52,'#151515'),q),I(69.2,'pop',L('should never repeat',1060,300,52),q),
 I(70.62,'wipe',AR('M640,480 C760,420 880,420 980,470')),
 I(70.8,'fade',t=>BIG(fmt(lerp(t,70.8,72.2,0,10000)),1020,380,150,'#151515'),{idle:'pulse'}),
 I(71.6,'wipe',L('people hear it',1060,570,60)),
 I(72.0,'slideR',H('sad',1580,520,420),{sfx:0,idle:'bob'}),
]},
// 7 · carries it with it
{from:73.18,to:84.94,items:[
 I(73.2,'wipe',L('the edit: perfect',160,140,64,'#151515')),
 I(74.0,'pop',`<div class="lbl" data-k="text" style="left:740px;top:130px;font:900 70px Poppins;color:#E8A92E">★★★★★</div>`,{sfx:0,idle:'pulse'}),
 I(75.04,'wipe',L('but the music:',160,300,64,'#151515')),
 I(76.4,'stamp',ST('HARAM',740,280,'#E31B1B',-6,64)),
 I(77.0,'wipe',L('→ the edit carries it',1100,300,56)),
 I(78.56,'pop',P('POST',160,520,'#2F80ED',56),q),I(79.0,'wipe',AR('M400,560 C500,500 590,500 660,560')),
 I(79.5,'pop',H('walk-phone',700,480,300),{sfx:0,idle:'bob'}),I(79.9,'pop',H('walk-phone',900,480,300,1),{sfx:0,idle:'bob'}),I(80.3,'pop',H('walk-phone',1100,480,300),{sfx:0,idle:'bob'}),I(80.7,'pop',H('walk-phone',1300,480,300,1),{sfx:0,idle:'bob'}),
 I(81.5,'wipe',L('every listener hears what YOU chose',760,820,56)),
 I(83.0,'pop',P('your choice',160,700,'#E31B1B',44),q),
]},
// 8 · the visuals (stadium)
{from:84.94,to:101.26,items:[
 I(84.95,'pop',N(2,60,86),q),I(85.1,'pop',Y('The visuals',130,80,56),q),
 I(87.02,'fade',IMGF('2-stadium',110,200,1100,640),{idle:'zoom'}),
 I(87.6,'pop',P('players',1290,230,'#151515',44),q),
 I(89.76,'pop',P('crowd',1290,320,'#151515',44),q),I(90.8,'pop',P('stands',1290,410,'#151515',44),q),I(91.6,'pop',P('adverts',1290,500,'#151515',44),q),I(93.6,'pop',P('interviews',1290,590,'#151515',44),q),
 I(95.22,'fade',BLUR(640,480,420,260),{idle:'glow'}),
 I(96.4,'wipe',L('exposed awrah',1290,720,60),{idle:'pulse'}),
 I(98.6,'pop',L("not meant to look at",1290,800,44,'#151515'),q),
]},
// 9 · Quran 24:30 (calm)
{from:101.26,to:116.0,zoom:.03,quiet:1,items:[
 I(101.3,'fade',`<div class="plate" data-k="text">QURAN</div><div class="chalk" data-k="bg"></div>`),
 I(101.6,'fade',H('explain',1430,380,620),{idle:'bob'}),
 I(103.16,'wipe',`<div class="chalk" data-k="text" style="background:transparent;border-color:transparent;box-shadow:none">"Tell the believing men to lower their gaze and guard their private parts. That is purer for them."<div class="src">Surah an-Nur 24:30</div></div>`,{d:3.4,idle:'glow'}),
 I(105.4,'fade',`<div class="a" data-k="icon" data-over="1" style="left:430px;top:620px;width:560px;height:10px;background:#F2C14E;border-radius:5px;opacity:.8"></div>`),
 I(107.2,'pop',P('purer for them',1500,240,'#1E7B4F',40)),
 I(111.5,'pop',P('the same command',1500,320,'#1E7B4F',36)),
 I(108.92,'rise',P('24:31 · the same for believing women',300,940,'#1E7B4F',36)),
 I(113.5,'pop',P('and to cover',1180,940,'#1E7B4F',36)),
]},
// 10 · 1× vs 100×
{from:116.0,to:130.82,items:[
 I(116.0,'fade',`<div class="a" data-k="icon" style="left:880px;top:120px;width:8px;height:700px;background:#ddd"></div>`),
 I(117.78,'wipe',L('watching a match',160,140,60,'#151515')),
 I(118.6,'stamp',BIG('1×',260,230,150,'#1FA34A')),I(119.4,'wipe',L('passes in a second',160,430,52,'#151515')),
 I(121.1,'wipe',L('making an edit',1000,140,60,'#151515')),
 I(122.0,'fade',t=>BIG(Math.round(lerp(t,122.0,124.5,1,100))+'×',1060,230,150,'#E31B1B'),{idle:'pulse'}),
 I(125.7,'pop',P('frame by frame',1000,450,'#151515',44),q),I(127.0,'pop',P('slow-mo',1440,450,'#151515',44),q),I(127.8,'pop',P('zoom in',1000,550,'#151515',44),q),
 I(129.0,'pop',CLOCK15(1400,560),{sfx:0,idle:'pulse'}),I(129.2,'wipe',L('for hours',1000,700,60)),
]},
// 11 · turn your eyes away (calm)
{from:130.82,to:149.52,zoom:.03,quiet:1,items:[
 I(130.9,'rise',CARD('He asked about a <span style="color:#E8A92E">sudden glance</span>.<br>The Prophet ﷺ said: <span style="color:#1E7B4F">"Turn your eyes away."</span>',260,140,1400,56),{idle:'glow'}),
 I(133.0,'slideR',H('hadi-think',1500,560,420),{idle:'bob',out:140.2}),
 I(135.0,'pop',P('a sudden glance',260,520,'#E8A92E',44),q),
 I(136.7,'pop',L("someone he shouldn't look at",1150,880,40,'#151515'),q),
 I(138.4,'pop',L('the Prophet ﷺ told him…',760,525,48,'#151515'),q),
 I(139.98,'fade',REF('Sahih Muslim 2159',830,470)),
 I(140.4,'fade',H('stop',1500,560,420),{idle:'bob'}),
 I(141.9,'wipe',L('1 accidental glance → turn away',160,640,56,'#1FA34A')),
 I(144.3,'pop',P('turn away',1080,640,'#1FA34A',40),q),
 I(145.34,'wipe',L('replaying it ×100 while you cut?',160,760,56),{idle:'pulse'}),
 I(147.4,'pop',P('×100',1100,760,'#E31B1B',44),q),
]},
// 12 · men's awrah
{from:149.52,to:164.42,items:[
 I(149.6,'pop',Y('men have an awrah too',110,80,56),q),
 I(151.42,'slideL',H('stand',220,180,700),{sfx:0}),
 I(153.1,'fade',`<div class="a" data-k="icon" data-over="1" style="left:425px;top:595px;width:165px;height:135px;background:rgba(227,27,27,.35);border:6px dashed #E31B1B;border-radius:12px"></div>`,{idle:'pulse'}),
 I(153.6,'wipe',L('← navel',700,570,52,'#151515')),I(154.4,'wipe',L('← knees',700,700,52,'#151515')),
 I(155.0,'pop',L('= awrah',930,630,64),q),
 I(156.5,'pop',L('athletes barely covered',1150,200,48,'#151515'),q),
 I(159.5,'pop',P('swimming',1150,300,'#151515',48),q),I(160.4,'pop',P('wrestling',1150,420,'#151515',48),q),I(161.2,'pop',P('bodybuilding',1150,540,'#151515',48),q),
 I(162.64,'wipe',L('same rule',1160,680,64),{idle:'pulse'}),
]},
// 13 · check every clip
{from:164.42,to:175.4,items:[
 I(164.5,'pop',Y('check every clip',110,80,56),q),
 I(166.8,'slideR',H('raise-hand',1500,480,460),{sfx:0,idle:'bob'}),
 I(167.6,'pop',L('not properly covered?',160,200,52),q),
 I(169.88,'pop',BOX('✂ cut',160,320,64),q),I(170.8,'pop',BOX('▢ crop',560,320,64),q),I(171.6,'pop',BOX('▓ blur',980,320,64),{sfx:0,idle:'pulse'}),
 I(172.72,'stamp',ST("CAN'T? DON'T USE IT",420,600,'#E31B1B',-5,64)),
]},
// 14 · the answer
{from:175.4,to:192.54,items:[
 I(175.4,'pop',Y('so, is it haram?',110,80,56),q),
 I(178.46,'pop',P('editing itself: NOT haram ✓',110,200,'#1FA34A',54),q),
 I(180.48,'pop',P('cutting',160,360,'#151515',44),q),I(181.5,'pop',P('timing',440,360,'#151515',44),q),I(182.7,'pop',P('effects',700,360,'#151515',44),q),
 I(183.8,'wipe',L('= a skill',980,360,60,'#151515')),
 I(185.42,'wipe',L('it depends on what you put in',160,520,64)),
 I(187.4,'pop',P('halal or haram?',1150,525,'#151515',40),q),
 I(188.88,'pop',L('sound clean ✓',160,680,60,'#1FA34A'),q),I(189.9,'pop',L('visuals clean ✓',700,680,60,'#1FA34A'),q),
 I(190.9,'pop',P("you're fine",1260,680,'#1FA34A',52),{sfx:0,idle:'pulse'}),
 I(191.0,'slideR',H('celebrate',1520,360,420),{sfx:0,idle:'bob'}),
]},
// 15 · the problem
{from:192.54,to:199.92,items:[
 I(192.6,'wipe',L('haram lyrics',160,220,64)),
 I(193.6,'wipe',L('haram instruments',160,340,64)),
 I(195.32,'wipe',L("clips that shouldn't be shown",160,460,64)),
 I(196.6,'slideR',H('sad',1500,440,460),{sfx:0,idle:'bob'}),
 I(197.4,'wipe',`<div class="a" data-k="icon" style="left:140px;top:600px;width:1100px;height:8px;background:#151515"></div>`),
 I(198.2,'stamp',ST('PROBLEM',400,660,'#E31B1B',-6,80)),
]},
// 16 · the halal way
{from:199.92,to:212.94,items:[
 I(199.95,'pop',Y('the good news',110,80,56),q),
 I(201.2,'fade',IMGF('3-commentator',110,200,1000,600),{idle:'zoom'}),
 I(203.82,'pop',P('crowd noise',1200,260,'#1FA34A',48),q),I(205.0,'pop',P('commentary',1200,380,'#1FA34A',48),q),I(206.2,'pop',P('sound effects',1200,500,'#1FA34A',48),q),
 I(206.9,'wipe',L('instead of music',1200,620,56,'#151515')),
 I(208.0,'wipe',WAVE(1200,720,560,'#1FA34A',30),{idle:'pulse'}),
 I(210.4,'pop',P('commentator + crowd only',1200,840,'#151515',40),q),
]},
// 17 · ending
{from:212.94,to:217.9,zoom:.04,items:[
 I(213.0,'wipe',L('not worth your',420,330,96,'#151515')),
 I(214.0,'slideR',H('point-up',1500,420,460),{sfx:0,idle:'bob'}),
 I(215.4,'wipe',L('deen & dignity',420,470,120,'#1E7B4F'),{idle:'glow'}),
]},
];
const TMAP=[[0,0],[1000,1000]];const VO_PARTS=[['vo.mp3',0]];const VO_TOTAL=217.23;
