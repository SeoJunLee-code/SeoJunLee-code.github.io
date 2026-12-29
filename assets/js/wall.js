// The wall: one field of blocks behind the home page. Every section with data-wall is one arrangement of it,
// and the blocks turn over from one arrangement to the next as the section edge passes them.
// A featured study is told in two arrangements: what the question assumes (pre), then what the data shows. Scrolling through
// the section moves only the blocks that differ, the numbers count along, and the answer appears when they have settled.
// Heights and counts come from the page's own data attributes. Without WebGL 2 the page keeps its still charts.
(function () {
  'use strict';
  var root = document.documentElement, canvas = document.getElementById('wall');
  if (!canvas) return;
  var gl = canvas.getContext('webgl2', { antialias: true, alpha: false, powerPreference: 'high-performance' });
  if (!gl) return;
  var calm = matchMedia('(prefers-reduced-motion:reduce)').matches, dirty = true;
  try { if (localStorage.getItem('still') === '1') calm = true; } catch (e) {}
  // Letter outlines (1000 units per em), taken from the two site fonts so the wall never waits for a font file.
  var AEVORIN = {"w":7248,"g":[["M50 0H344L410 -132H788L852 0H1148L784 -676H414ZM484 -303 599 -536H600L715 -303Z",0,1195],["M60 0H889V-181H343V-254H838V-422H343V-494H889V-675H60Z",1195,962],["M384 0H728L1070 -675H784L557 -194H556L326 -675H41Z",2157,1116],["M563 8Q795 8 941 -80Q1087 -168 1087 -337Q1087 -507 941 -594Q795 -682 563 -682Q331 -682 186 -595Q40 -508 40 -337Q40 -168 186 -80Q332 8 563 8ZM563 -173Q456 -173 390 -214Q323 -256 323 -337Q323 -419 390 -460Q456 -501 563 -501Q671 -501 738 -460Q804 -419 804 -337Q804 -256 738 -214Q671 -173 563 -173Z",3273,1130],["M70 0H353V-213H677Q823 -213 910 -268Q997 -323 997 -444Q997 -566 915 -620Q833 -675 697 -675H70ZM704 0H1024L706 -316H418ZM353 -383V-494H616Q667 -494 690 -481Q714 -468 714 -438Q714 -409 691 -396Q668 -383 616 -383Z",4403,1074],["M112 0H392V-675H112Z",5476,513],["M70 0H353V-481H355L715 0H1160V-675H877V-213H876L527 -675H70Z",5990,1258]]}, BEYOND = {"w":6465,"g":[["M57 -707H236V0H57ZM229 -707H342Q416 -707 472 -685Q527 -663 558 -623Q588 -582 588 -528Q588 -476 558 -437Q528 -397 473 -376Q417 -355 342 -355H229L470 -386V-356L229 -387H354Q435 -387 495 -364Q555 -341 587 -298Q619 -255 619 -196Q619 -138 587 -93Q555 -49 495 -24Q435 0 354 0H229ZM395 -232Q395 -256 376 -269Q358 -281 325 -281H244V-184H325Q358 -184 376 -196Q395 -209 395 -232ZM381 -490Q381 -512 364 -523Q348 -535 316 -535H244V-445H316Q348 -445 364 -457Q381 -469 381 -490Z",0,648],["M25 -252Q25 -330 61 -391Q97 -451 160 -484Q223 -518 302 -518Q381 -518 442 -484Q503 -451 537 -391Q570 -331 570 -252Q570 -229 566 -203H122V-309H386L379 -304Q379 -322 370 -337Q360 -352 343 -360Q326 -369 302 -369Q277 -369 258 -360Q239 -351 228 -334Q217 -317 217 -295V-217Q217 -193 229 -174Q241 -155 262 -145Q283 -135 310 -135Q336 -135 354 -145Q372 -155 381 -174L552 -116Q520 -55 458 -21Q396 14 310 14Q224 14 160 -20Q96 -53 61 -113Q25 -173 25 -252Z",608,596],["M16 -504H220L392 0H218ZM218 0 313 -210H329L321 -206L427 -504H631L335 211H131Z",1164,646],["M25 -252Q25 -327 61 -388Q97 -448 159 -483Q222 -518 298 -518Q375 -518 437 -483Q499 -448 535 -388Q570 -327 570 -252Q570 -178 535 -117Q499 -56 437 -21Q375 14 298 14Q222 14 159 -21Q97 -56 61 -117Q25 -178 25 -252ZM387 -252Q387 -278 375 -299Q364 -319 344 -331Q323 -342 298 -342Q272 -342 252 -331Q232 -319 221 -299Q209 -278 209 -252Q209 -227 221 -206Q232 -186 252 -174Q272 -162 298 -162Q323 -162 344 -174Q364 -185 375 -206Q387 -227 387 -252Z",1771,596],["M53 -504H248V0H53ZM326 -342Q302 -342 284 -330Q267 -317 257 -291Q248 -265 248 -223L229 -332V-428H264L229 -332Q229 -387 252 -429Q275 -471 317 -494Q358 -518 411 -518Q469 -518 511 -490Q554 -462 577 -411Q600 -359 600 -289V0H404V-254Q404 -295 383 -318Q362 -342 326 -342Z",2326,652],["M590 -707H395V-386L417 -252L395 -102V0H590ZM379 -59H440V-445H379L429 -252Q429 -346 409 -405Q389 -464 350 -491Q312 -518 256 -518Q188 -518 136 -483Q84 -448 55 -388Q25 -327 25 -252Q25 -177 55 -116Q84 -56 136 -21Q188 14 256 14Q312 14 350 -14Q389 -41 409 -100Q429 -158 429 -252ZM221 -252Q221 -278 232 -299Q243 -319 264 -331Q284 -342 310 -342Q335 -342 355 -331Q375 -319 387 -299Q398 -278 398 -252Q398 -227 387 -206Q375 -186 355 -174Q335 -162 310 -162Q284 -162 264 -174Q243 -186 232 -206Q221 -226 221 -252Z",2939,643],["M14 -707H232L426 0L270 -290H426V0H240ZM465 -707H600L611 -597V-384H494L611 -597L441 0H270ZM494 -597 506 -707H641L836 0L680 -290H836V0H664ZM873 -707H1092L865 0H680Z",3736,1105],["M53 -707H248V0H53ZM326 -342Q302 -342 284 -330Q267 -317 257 -291Q248 -265 248 -223L229 -332V-428H264L229 -332Q229 -387 252 -429Q275 -471 317 -494Q358 -518 411 -518Q469 -518 511 -490Q554 -462 577 -411Q600 -359 600 -289V0H404V-254Q404 -295 383 -318Q362 -342 326 -342Z",4801,652],["M256 14Q189 14 137 -21Q84 -56 55 -116Q25 -177 25 -252Q25 -327 55 -388Q84 -448 137 -483Q189 -518 256 -518Q312 -518 351 -491Q389 -464 409 -405Q429 -346 429 -252L379 -445H440V-59H379L429 -252Q429 -158 409 -100Q389 -41 351 -14Q312 14 256 14ZM398 -252Q398 -278 387 -299Q376 -319 355 -331Q335 -342 310 -342Q284 -342 264 -331Q244 -319 232 -299Q221 -278 221 -252Q221 -227 232 -206Q244 -186 264 -174Q284 -162 310 -162Q335 -162 355 -174Q376 -186 387 -206Q398 -227 398 -252ZM395 0V-102L417 -252L395 -386V-504H590V0Z",5413,643],["M27 -504H414V-355H27ZM109 -215V-629H305V-228Q305 -196 318 -183Q331 -170 362 -170Q387 -170 414 -177V-3Q371 14 317 14Q249 14 203 -12Q156 -38 133 -89Q109 -140 109 -215Z",6016,449]]}, EXISTS = {"w":3019,"g":[["M57 -707H260V0H57ZM258 -191H539V0H258ZM258 -438H504V-270H258ZM258 -707H531V-516H258Z",0,588],["M188 -252 16 -504H243L309 -396L301 -398H316L309 -396L375 -504H603L431 -252L602 0H374L309 -107L316 -104H301L309 -107L244 0H17Z",548,618],["M53 -504H248V0H53ZM40 -654Q40 -685 55 -709Q69 -734 95 -748Q120 -762 150 -762Q182 -762 207 -748Q232 -734 247 -709Q261 -685 261 -654Q261 -624 247 -600Q232 -575 207 -561Q182 -547 150 -547Q120 -547 95 -561Q69 -575 55 -600Q40 -624 40 -654Z",1126,301],["M25 -54 113 -176Q146 -155 177 -145Q207 -135 236 -135Q258 -135 269 -140Q279 -145 279 -154Q279 -160 275 -165Q271 -169 262 -173Q252 -177 236 -180L214 -185Q130 -203 85 -244Q41 -284 41 -343Q41 -393 71 -433Q102 -473 154 -495Q207 -518 271 -518Q321 -518 370 -504Q418 -490 467 -461L382 -334Q356 -352 329 -360Q301 -369 271 -369Q250 -369 238 -364Q227 -359 227 -351Q227 -347 229 -343Q232 -340 239 -337Q245 -335 255 -332L279 -326Q375 -304 420 -264Q465 -224 465 -162Q465 -110 437 -71Q408 -31 356 -9Q304 14 236 14Q175 14 119 -4Q62 -22 25 -54Z",1387,490],["M27 -504H414V-355H27ZM109 -215V-629H305V-228Q305 -196 318 -183Q331 -170 362 -170Q387 -170 414 -177V-3Q371 14 317 14Q249 14 203 -12Q156 -38 133 -89Q109 -140 109 -215Z",1837,449],["M25 -54 113 -176Q146 -155 177 -145Q207 -135 236 -135Q258 -135 269 -140Q279 -145 279 -154Q279 -160 275 -165Q271 -169 262 -173Q252 -177 236 -180L214 -185Q130 -203 85 -244Q41 -284 41 -343Q41 -393 71 -433Q102 -473 154 -495Q207 -518 271 -518Q321 -518 370 -504Q418 -490 467 -461L382 -334Q356 -352 329 -360Q301 -369 271 -369Q250 -369 238 -364Q227 -359 227 -351Q227 -347 229 -343Q232 -340 239 -337Q245 -335 255 -332L279 -326Q375 -304 420 -264Q465 -224 465 -162Q465 -110 437 -71Q408 -31 356 -9Q304 14 236 14Q175 14 119 -4Q62 -22 25 -54Z",2246,490],["M45 -99Q45 -131 60 -156Q75 -182 102 -196Q128 -211 161 -211Q194 -211 221 -196Q247 -182 262 -156Q277 -131 277 -99Q277 -67 262 -42Q247 -16 221 -1Q194 14 161 14Q128 14 102 -1Q75 -16 60 -42Q45 -67 45 -99Z",2697,322]]};

  var BLUE = [42, 59, 255], RED = [255, 74, 46], INK = [13, 15, 30], WHITE = [255, 255, 255], PAPER = [236, 238, 242], CORAL = [255, 130, 108], DEEP = [24, 34, 176];
  var DEPTH = 8, LIFT = 24;                       // blocks can sink 8 cells and rise 24

  // ---------------------------------------------------------------- shaders
  // Each block's state is worked out once per frame (STATE, kept with transform feedback) and both drawing passes read it,
  // instead of repeating the whole calculation for every corner of every block in the shadow pass and again in the main one.
  var STATE = `#version 300 es
  precision highp float; precision highp int;
  uniform ivec2 uGrid; uniform ivec3 uPart; uniform sampler2D uA, uB; uniform mat4 uVP;
  uniform float uEdge, uTime, uRadial, uSwell, uOnly; uniform vec3 uPtr; uniform vec3 uShock[4]; uniform vec4 uHot;
  out vec4 oBox, oTurn; flat out uvec2 oCol;
  float hash(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
  float hgt(float a){return a*255./8.-${DEPTH}.;}
  uint pack(vec3 c){uvec3 v=uvec3(c*255.+.5);return v.r|v.g<<8|v.b<<16;}
  void main(){
    ivec2 ij=uPart.xy+ivec2(gl_VertexID%uPart.z,gl_VertexID/uPart.z);
    vec2 c=vec2(ij)-.5*vec2(uGrid-1);
    vec4 A=texelFetch(uA,ij,0),B=texelFetch(uB,ij,0);
    float rnd=hash(vec2(ij));
    vec4 q=uVP*vec4(c,0.,1.); float sy=q.y/q.w;
    float t=mix(clamp((uEdge-sy-rnd*.28)/.42,0.,1.), clamp((uEdge*1.8-length(c)/(.5*length(vec2(uGrid)))-rnd*.3)/.45,0.,1.), uRadial);
    if(uOnly>.5&&A==B) t=0.;                               // inside one study only the blocks that change move
    float e=t*t*(3.-2.*t), pop=sin(3.14159*e);
    float h=mix(hgt(A.a),hgt(B.a),e), kick=0.;
    float w=sin(c.x*.085+uTime*.7)*sin(c.y*.11-uTime*.55)+.6*sin((c.x+c.y)*.05-uTime*.9);
    h+=w*uSwell;
    float pd=length(c-uPtr.xy); kick+=uPtr.z*6.5*exp(-pd*pd/90.);
    for(int k=0;k<4;k++){float age=uTime-uShock[k].z;if(age>0.&&age<4.){float r=length(c-uShock[k].xy)-age*62.;kick+=11.*exp(-r*r/38.)*exp(-age*1.15);}}
    h+=kick;
    float fly=step(.972,hash(vec2(ij)+7.3))*pop;            // a few blocks leave the wall on the way
    float loose=smoothstep(0.,.2,t)*(1.-smoothstep(.8,1.,t)); bool turned=t>=.8;
    float top=h+pop*(3.+9.*rnd)+fly*(18.+40.*rnd);
    float len=mix(top+${DEPTH}.+2., 1., loose);
    float size=mix(.98,.86,loose)*(1.+fly*.9);
    oBox=vec4(top-len*.5,size,len*mix(1.,size,loose),0.);  // centre height, width, height
    oTurn=vec4(1.,0.,1.,0.);
    if(loose>0.){                                          // a quarter turn brings the new face to the front
      float ang=turned?0.:1.5708*smoothstep(.2,.8,t), yz=fly*loose*3.*(rnd-.5);
      oTurn=vec4(cos(ang),sin(ang),cos(yz),sin(yz));
    }
    // face 2 (+y) turns to the front during the quarter turn and carries the new colour
    float hot=uHot.a*smoothstep(1.5,7.,kick);
    oCol=uvec2(pack(mix(turned?B.rgb:A.rgb,uHot.rgb,hot)),pack(mix(t>0.?B.rgb:A.rgb,uHot.rgb,hot)));
    gl_Position=vec4(0.); gl_PointSize=1.;
  }`;
  var COMMON = `#version 300 es
  precision highp float; precision highp int;
  layout(location=0) in vec4 aBox; layout(location=1) in vec4 aTurn; layout(location=2) in uvec2 aCol;
  uniform ivec2 uGrid; uniform ivec3 uPart; uniform mat4 uVP, uLight; uniform vec4 uEye;
  // the 24 corners of a cube, four per face
  const vec3 N[6]=vec3[6](vec3(0,0,1),vec3(0,-1,0),vec3(0,1,0),vec3(1,0,0),vec3(-1,0,0),vec3(0,0,-1));
  const vec3 T[6]=vec3[6](vec3(1,0,0),vec3(1,0,0),vec3(-1,0,0),vec3(0,1,0),vec3(0,-1,0),vec3(-1,0,0));
  vec3 turn(vec3 v){v=vec3(v.x,aTurn.x*v.y-aTurn.y*v.z,aTurn.y*v.y+aTurn.x*v.z);return vec3(aTurn.z*v.x-aTurn.w*v.y,aTurn.w*v.x+aTurn.z*v.y,v.z);}
  // A box never shows more than three of its faces: along each axis, take the one turned to the eye (or to the sun, for shadows).
  vec3 place(out int f,out vec3 n){
    vec3 c=vec3(vec2(uPart.xy+ivec2(gl_InstanceID%uPart.z,gl_InstanceID/uPart.z))-.5*vec2(uGrid-1),aBox.x), to=uEye.xyz-c*uEye.w;
    int s=gl_VertexID/4, v=gl_VertexID%4;
    f=s==0?0:s==1?(dot(turn(vec3(0,1,0)),to)>0.?2:1):(dot(turn(vec3(1,0,0)),to)>0.?3:4);
    n=N[f]; vec3 a=T[f],b=cross(n,a);
    vec3 p=(n+a*((v==1||v==2)?1.:-1.)+b*((v>1)?1.:-1.))*.5;
    n=turn(n);
    return c+turn(p*aBox.yyz);
  }`;
  var VS = COMMON + `
  out vec3 vN,vC,vW; out vec4 vS;
  void main(){int f;vec3 n,w=place(f,n);vN=n;uint k=f==2?aCol.y:aCol.x;vC=vec3(k&255u,k>>8&255u,k>>16&255u)/255.;vW=w;vS=uLight*vec4(w+n*.12,1.);gl_Position=uVP*vec4(w,1.);}`;
  var FS = `#version 300 es
  precision highp float; precision highp sampler2DShadow;
  in vec3 vN,vC,vW; in vec4 vS; out vec4 o;
  uniform sampler2DShadow uShadow; uniform vec3 uSun, uTint; uniform float uShadowOn;
  void main(){
    vec3 n=normalize(vN); float d=max(dot(n,uSun),0.)/uSun.z;
    float lit=1.;
    if(uShadowOn>.5&&d>0.){vec3 s=vS.xyz/vS.w*.5+.5;lit=0.;float r=1./2048.;
      for(int i=0;i<4;i++){vec2 k=vec2(i&1,i>>1)*1.6-.8;lit+=texture(uShadow,vec3(s.xy+k*r,s.z-.0012));}lit*=.25;}
    float l=min(d,1.15)*lit;
    vec3 shade=vC*mix(uTint,vec3(1.),.18)*.62;               // shadows keep the colour of the wall
    vec3 c=mix(shade,vC,clamp(l,0.,1.))+max(l-1.,0.)*.35;
    if(n.z<.5) c*=mix(1.,.86,smoothstep(0.,-8.,vW.z));
    if(vW.z<-.5) c*=mix(1.,.45,clamp(-vW.z/8.,0.,1.));      // pits get dark
    o=vec4(c,1.);
  }`;
  var DVS = COMMON + `
  void main(){int f;vec3 n;gl_Position=uLight*vec4(place(f,n),1.);}`;
  var DFS = `#version 300 es
  precision mediump float; void main(){}`;

  // Compiling is started here and its result is only read in begin(), so the browser can do it off the main thread.
  function program(v, f, keep) {
    var p = gl.createProgram();
    [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(function (x) { var s = gl.createShader(x[0]); gl.shaderSource(s, x[1]); gl.compileShader(s); gl.attachShader(p, s); });
    if (keep) gl.transformFeedbackVaryings(p, keep, gl.INTERLEAVED_ATTRIBS);
    gl.linkProgram(p); return { p: p, u: {} };
  }
  function check(q) {
    if (!gl.getProgramParameter(q.p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(q.p) + gl.getAttachedShaders(q.p).map(function (s) { return gl.getShaderInfoLog(s); }).join(' '));
    for (var i = 0, n = gl.getProgramParameter(q.p, gl.ACTIVE_UNIFORMS); i < n; i++) { var name = gl.getActiveUniform(q.p, i).name; q.u[name.replace('[0]', '')] = gl.getUniformLocation(q.p, name); }
  }
  var parallel = gl.getExtension('KHR_parallel_shader_compile');
  var state = program(STATE, DFS, ['oBox', 'oTurn', 'oCol']), main = program(VS, FS), depth = program(DVS, DFS);

  var vao = gl.createVertexArray(); gl.bindVertexArray(vao);
  var idx = []; for (var f = 0; f < 3; f++) idx.push(f * 4, f * 4 + 1, f * 4 + 2, f * 4, f * 4 + 2, f * 4 + 3);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint8Array(idx), gl.STATIC_DRAW);
  var STRIDE = 40, blocks = gl.createBuffer(), feedback = gl.createTransformFeedback(), points = gl.createVertexArray();
  gl.bindBuffer(gl.ARRAY_BUFFER, blocks);
  gl.vertexAttribPointer(0, 4, gl.FLOAT, false, STRIDE, 0); gl.vertexAttribPointer(1, 4, gl.FLOAT, false, STRIDE, 16); gl.vertexAttribIPointer(2, 2, gl.UNSIGNED_INT, STRIDE, 32);
  [0, 1, 2].forEach(function (a) { gl.enableVertexAttribArray(a); gl.vertexAttribDivisor(a, 1); });
  gl.bindBuffer(gl.ARRAY_BUFFER, null); gl.bindVertexArray(null);
  var shadowTex = gl.createTexture(), fb = gl.createFramebuffer();
  gl.bindTexture(gl.TEXTURE_2D, shadowTex); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.DEPTH_COMPONENT24, 2048, 2048);
  [[gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (x) { gl.texParameteri(gl.TEXTURE_2D, x[0], x[1]); });
  gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, shadowTex, 0); gl.drawBuffers([gl.NONE]); gl.bindFramebuffer(gl.FRAMEBUFFER, null);

  // ---------------------------------------------------------------- small matrix helpers (column major)
  function mul(a, b) { var o = new Float32Array(16); for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++) { var s = 0; for (var k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; }
  function norm(v) { var l = Math.hypot(v[0], v[1], v[2]); return [v[0] / l, v[1] / l, v[2] / l]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function look(e, c) {
    var z = norm([e[0] - c[0], e[1] - c[1], e[2] - c[2]]), x = norm(cross([0, 1, 0], z)), y = cross(z, x);
    var d = function (v) { return -(v[0] * e[0] + v[1] * e[1] + v[2] * e[2]); };
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, d(x), d(y), d(z), 1]);
  }
  function persp(fov, asp, n, f) { var t = 1 / Math.tan(fov / 2); return new Float32Array([t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]); }
  function ortho(l, r, b, t, n, f) { return new Float32Array([2 / (r - l), 0, 0, 0, 0, 2 / (t - b), 0, 0, 0, 0, -2 / (f - n), 0, -(r + l) / (r - l), -(t + b) / (t - b), -(f + n) / (f - n), 1]); }
  var SUN = norm([-.62, .74, 1]);

  // ---------------------------------------------------------------- arrangements
  var coarse = false, W, H, C, R, vw, vh, dpr = Math.min(devicePixelRatio || 1, 1.75), light, scenes = [];
  function Field(bg) {
    var hi = 0, d = new Uint8Array(C * R * 4), enc = function (h) { return Math.max(0, Math.min(255, Math.round((h + DEPTH) * 8))); };
    for (var i = 0; i < C * R; i++) { d[i * 4] = bg[0]; d[i * 4 + 1] = bg[1]; d[i * 4 + 2] = bg[2]; d[i * 4 + 3] = enc(0); }
    var ox = Math.floor((C - W) / 2), oy = Math.floor((R - H) / 2);
    return {
      data: d, top: function () { return hi; },
      set: function (u, v, c, h) {                 // u from the left, v from the top of the visible part
        var x = Math.round(u) + ox, y = R - 1 - (Math.round(v) + oy); if (x < 0 || y < 0 || x >= C || y >= R) return;
        var k = (y * C + x) * 4; d[k] = c[0]; d[k + 1] = c[1]; d[k + 2] = c[2]; d[k + 3] = enc(h); if (h > hi) hi = h;
      },
      rect: function (u, v, w, h, c, z) { for (var a = 0; a < w; a++) for (var b = 0; b < h; b++) this.set(Math.round(u) + a, Math.round(v) + b, c, z); }
    };
  }
  // Fill letters into the field. word: [advance, [path, x, width]...]; the word is fitted to w cells wide with its baseline at v.
  function letters(F, word, u, v, w, tall, paint) {
    var S = 4, sx = w / word.w, sy = sx * (tall || 1), top = 760 * sy;
    word.g.forEach(function (g, gi) {
      var cw = Math.ceil(g[2] * sx) + 3, ch = Math.ceil(1000 * sy) + 4, c = document.createElement('canvas'); c.width = cw * S; c.height = ch * S;
      var x = c.getContext('2d', { willReadFrequently: true }), gx = u + g[1] * sx, x0 = Math.floor(gx) - 1, y0 = Math.floor(v - top) - 1;
      x.setTransform(sx * S, 0, 0, sy * S, (gx - x0) * S, (v - y0) * S); x.fill(new Path2D(g[0]));
      var px = x.getImageData(0, 0, cw * S, ch * S).data;
      for (var a = 0; a < cw; a++) for (var b = 0; b < ch; b++) {
        var s = 0; for (var i = 0; i < S; i++) for (var j = 0; j < S; j++) s += px[((b * S + j) * cw * S + a * S + i) * 4 + 3];
        if (s / (255 * S * S) > .5) { var p = paint(x0 + a, y0 + b, gi, (y0 + b - v) / (sy * 700)); F.set(x0 + a, y0 + b, p[0], p[1]); }
      }
    });
  }
  function waffle(F, u, v, cols, rows, pitch, n, k, on, off) {      // n tiles, the first k of them "on", filled from the bottom left
    var s = pitch > 3 ? pitch - 1 : Math.max(1, pitch - 1);
    for (var i = 0; i < n; i++) { var c = i % cols, r = Math.floor(i / cols), z = i < k ? on : off; F.rect(u + c * pitch, v + (rows - 1 - r) * pitch, s, s, z[0], z[1]); }
  }
  var wide;
  var BUILD = {
    blank: function () { return { bg: PAPER, field: Field(PAPER), cam: [0, 0, 1] }; },
    hero: function (el) {
      var F = Field(BLUE), h = Math.max(5, W * .058), paint = function (x, y, gi, r) {
        return gi === 0 && r > -.36 && r < -.0 && x > heroBar[0] && x < heroBar[1] ? [RED, h + 4] : [WHITE, h];
      }, heroBar = [0, 0];
      if (wide) {
        var w = W * .88, u = W * .055, tall = Math.min(1.6, H * .5 / (w / AEVORIN.w * 700)), sx = w / AEVORIN.w;
        heroBar = [u + 395 * sx, u + 800 * sx];
        letters(F, AEVORIN, u, H * .64, w, tall, paint);
      } else {
        [[0, 3], [3, 7]].forEach(function (r, i) {
          var g = AEVORIN.g.slice(r[0], r[1]), x0 = g[0][1], last = g[g.length - 1], sub = { w: last[1] + last[2] - x0, g: g.map(function (q) { return [q[0], q[1] - x0, q[2]]; }) };
          var w = W * .92, sx = w / sub.w, tall = H * .235 / (sx * 700);
          heroBar = i ? [1e9, 0] : [W * .04 + 395 * sx, W * .04 + 800 * sx];
          letters(F, sub, W * .04, H * (i ? .655 : .385), w, tall, paint);
        });
      }
      return { bg: BLUE, field: F, cam: [.04, -.1, 1] };
    },
    // one tile per percent of the turns that were needed: kept tiles stand, forgotten ones sink
    kept: function (el, D, pre) {
      var F = Field(BLUE), n = D.groups.length, r = wide ? { u: W * .487, v: H * .13, w: W * .507, h: H * .74 } : { u: W * .04, v: H * .1, w: W * .92, h: H * .4 }, gap = 5, p = Math.max(2, Math.floor(Math.min((r.w - gap) / n, r.h * .86) / 10)), s = p * 10;
      var u0 = r.u + (r.w - s * n - gap * (n - 1)) / 2, v0 = r.v + (r.h - s) / 2 + 2, at = [];
      D.groups.forEach(function (g, i) {
        var u = Math.round(u0 + i * (s + gap)), v = Math.round(v0);
        waffle(F, u, v, 10, 10, p, 100, pre ? 100 : Math.round(g[0]), [i ? CORAL : WHITE, i ? 7 : 12], [DEEP, -7]);
        at.push([u, v - 3, i ? 7 : 12]);
      });
      at.push([Math.round(u0), Math.round(v0) + s + (wide ? 11 : 13), 0]);
      return { bg: BLUE, field: F, cam: wide ? [-.36, -.3, 1.04] : [-.16, -.34, 1.02], drift: .3, at: at };
    },
    // one block per problem: the ones the majority got wrong stand up
    votes: function (el, D, pre) {
      var F = Field(RED), r = region(), cols = 12, rows = 10, gu = Math.round(r.w * .05);
      var p = Math.max(2, Math.floor(Math.min((r.w - gu) / 2 / cols, r.h * 1.04 / (rows * 2 + 3.4)))), gv = wide ? 15 : Math.round(p * 6), at = [], u0 = r.u + (r.w - cols * p * 2 - gu) / 2, v0 = r.v + (r.h - rows * p * 2 - gv) / 2 + 2;
      D.groups.forEach(function (g, i) {
        var u = Math.round(u0 + (i % 2) * (cols * p + gu)), v = Math.round(v0 + (i >> 1) * (rows * p + gv));
        waffle(F, u, v, cols, rows, p, g[1], pre ? 0 : g[0], [INK, 10], [WHITE, 3]);
        at.push([u, v + (rows - Math.ceil(g[1] / cols)) * p - 2, 3]);
      });
      at.push([Math.round(u0), Math.round(v0 + rows * p * 2 + gv) + (wide ? 7 : 10), 0]);
      return { bg: RED, field: F, cam: wide ? [-.34, -.3, 1.06] : [-.14, -.34, 1.02], drift: .3, at: at };
    },
    // cost of compacting against keeping everything (=1, the ridge)
    cost: function (el, D, pre) {
      var F = Field(BLUE), r = region(), n = D.groups.length, bw = Math.floor(r.w / n * .62), step = r.w / n, base = Math.round(r.v + r.h * .9), unit = r.h * .82 / D.max, at = [];
      D.groups.forEach(function (g, i) {
        var c = pre ? 1 : g[0], h = Math.max(1, Math.round(c * unit)), u = Math.round(r.u + i * step + (step - bw) / 2), over = c > 1;
        F.rect(u, base - h, bw, h, over ? RED : WHITE, over ? 17 : 9);
        at.push(Math.abs(c - 1) < .06 ? [u, base - unit - 3, 19] : [u, base - h - 2, over ? 17 : 9]);
      });
      var y = Math.round(base - unit);
      for (var x = Math.round(r.u - 2); x < r.u + r.w + 2; x++) if (Math.floor(x / 2) % 2) F.set(x, y, INK, 19);
      at.push([Math.round(r.u + (n - 2) * step + 4), y - 3, 19]);
      return { bg: BLUE, field: F, cam: wide ? [-.38, -.24, 1.04] : [-.18, -.28, 1.02], drift: .34, at: at };
    },
    night: function () { return { bg: INK, field: Field([24, 27, 52]), cam: [0, -.35, 1], swell: 1.6 }; },
    slogan: function () {
      var F = Field(BLUE), w = W * (wide ? .84 : .86), u = W * .07, sx = w / BEYOND.w, tall = 1.12, lh = 1000 * sx * tall, v = H * .36;
      var white = function () { return [WHITE, 9]; }, red = function () { return [RED, 15]; };
      if (wide) { letters(F, BEYOND, u, v, w, tall, white); letters(F, EXISTS, u, v + lh * .96, sx * EXISTS.w, tall, red); }
      else {                                       // three short lines on a phone
        var b = BEYOND.g.slice(0, 6), a = BEYOND.g.slice(6), end = b[5][1] + b[5][2], k = w / end, x0 = a[0][1];
        letters(F, { w: end, g: b }, u, H * .27, w, 1.35, white);
        letters(F, { w: a[3][1] + a[3][2] - x0, g: a.map(function (q) { return [q[0], q[1] - x0, q[2]]; }) }, u, H * .27 + 1120 * k, k * (a[3][1] + a[3][2] - x0), 1.35, white);
        letters(F, EXISTS, u, H * .27 + 2240 * k, k * EXISTS.w, 1.35, red);
      }
      return { bg: BLUE, field: F, cam: [.1, -.16, 1] };
    }
  };
  function region() { return wide ? { u: W * .5, v: H * .13, w: W * .46, h: H * .74 } : { u: W * .08, v: H * .1, w: W * .84, h: H * .4 }; }

  function layout() {
    vw = canvas.clientWidth; vh = canvas.clientHeight; wide = vw >= 1000 || vw > vh * 1.15;
    var cell = vw > 1000 ? vw / (coarse ? 130 : 172) : Math.max(vw / (coarse ? 72 : 92), 4.2);
    W = Math.round(vw / cell); H = Math.round(vh / cell);
    C = Math.min(400, Math.ceil(W * 1.34)); R = Math.ceil(H * 1.55); if ((C - W) % 2) C++; if ((R - H) % 2) R++;
    canvas.width = Math.round(vw * dpr); canvas.height = Math.round(vh * dpr);
    var view = look([SUN[0] * 200, SUN[1] * 200, SUN[2] * 200], [0, 0, 0]), b = [1e9, -1e9, 1e9, -1e9];
    for (var i = 0; i < 8; i++) {
      var x = (i & 1 ? .5 : -.5) * C, y = (i & 2 ? .5 : -.5) * R, z = i & 4 ? 26 : -9, a = view[0] * x + view[4] * y + view[8] * z, c = view[1] * x + view[5] * y + view[9] * z;
      b = [Math.min(b[0], a), Math.max(b[1], a), Math.min(b[2], c), Math.max(b[3], c)];
    }
    light = mul(ortho(b[0], b[1], b[2], b[3], 20, 420), view);
    scenes.forEach(function (s) { if (s.tex) gl.deleteTexture(s.tex); if (s.pre) gl.deleteTexture(s.pre.tex); }); dirty = true;
    scenes = [].map.call(document.querySelectorAll('[data-wall]'), function (el) {
      var kind = el.dataset.wall, D = el.dataset.groups ? { groups: JSON.parse(el.dataset.groups), max: +el.dataset.max } : null, s = { kind: kind, D: D }, old = scenes.filter(function (o) { return o.el === el; })[0];
      if (D) { s.from = { votes: 0, kept: 100, cost: 1 }[kind]; s.k = old ? old.k : undefined; }
      s.box = el.querySelector('.lbs');
      s.el = el; s.labels = [].slice.call(el.querySelectorAll('.lb'));
      s.nums = s.labels.map(function (l) { var b = l.querySelector('b'); if (!b) return null; b._full = b._full || b.textContent; return { b: b, full: b._full, to: parseFloat(b._full), d: (b._full.match(/^\d+\.(\d+)/) || ['', ''])[1].length }; });
      s.text = el.querySelector('.feat-t,.intro'); return s;
    });
    if (blank) gl.deleteTexture(blank.tex); blank = up(BUILD.blank());
    gl.bindBuffer(gl.ARRAY_BUFFER, blocks); gl.bufferData(gl.ARRAY_BUFFER, C * R * STRIDE, gl.DYNAMIC_COPY); gl.bindBuffer(gl.ARRAY_BUFFER, null);
    later(ahead);
  }
  // An arrangement is laid out when it first comes on screen, or before that, one at a time, while the browser is idle.
  function build(s) {
    if (s.tex) return;
    var b = BUILD[s.kind](s.el, s.D); for (var k in b) s[k] = b[k];
    up(s); if (s.D) s.pre = up(BUILD[s.kind](s.el, s.D, true));
  }
  function later(f) { if (window.requestIdleCallback) requestIdleCallback(f, { timeout: 1500 }); else setTimeout(f, 120); }
  function ahead() { var s = scenes.filter(function (o) { return !o.tex; })[0]; if (s) { build(s); later(ahead); } }
  var blank;
  function up(s) {
    s.tex = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, s.tex); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, C, R);
    gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, C, R, gl.RGBA, gl.UNSIGNED_BYTE, s.field.data); s.hi = s.field.top(); s.field = null;
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
    return s;
  }

  // ---------------------------------------------------------------- input
  var ptr = { x: 0, y: 0, tx: 0, ty: 0, z: 0, tz: 0, nx: 0, ny: 0, sx: 0, sy: 0 }, shocks = [[0, 0, -99], [0, 0, -99], [0, 0, -99], [0, 0, -99]], si = 0, inv = null;
  function onWall(cx, cy) {                      // screen point -> cell on the wall
    if (!cam.eye) return [0, 0];
    var a = cx / vw * 2 - 1, b = 1 - cy / vh * 2, t = Math.tan(FOV / 2), v = cam.view, asp = vw / vh;
    var d = [0, 1, 2].map(function (i) { return v[i * 4] * a * t * asp + v[i * 4 + 1] * b * t - v[i * 4 + 2]; });
    var k = -cam.eye[2] / d[2]; return [cam.eye[0] + d[0] * k, cam.eye[1] + d[1] * k];
  }
  {
    addEventListener('pointermove', function (e) {
      if (calm || e.pointerType === 'touch') return;
      ptr.nx = e.clientX / vw * 2 - 1; ptr.ny = e.clientY / vh * 2 - 1; ptr.cx = e.clientX; ptr.cy = e.clientY; ptr.tz = 1; wake();
    }, { passive: true });
    document.addEventListener('pointerleave', function () { ptr.tz = 0; wake(); });
    addEventListener('click', function (e) {
      if (calm || e.target.closest('a,button,iframe,input') || !e.target.closest('[data-wall]')) return;
      var p = onWall(e.clientX, e.clientY); shocks[si++ % 4] = [p[0], p[1], now]; wake(4000);
    });
  }

  // The button in the opening section stops all of this, and the choice is remembered.
  var still = document.querySelector('.still');
  function label() { still.textContent = calm ? still.dataset.off : still.dataset.on; }
  if (still) { label(); still.addEventListener('click', function () { calm = !calm; dirty = true; ptr.z = ptr.tz = 0; label(); try { localStorage.setItem('still', calm ? '1' : '0'); } catch (e) {} }); }

  // ---------------------------------------------------------------- frame
  var FOV = .56, cam = {}, now = 0, start = null, last = 0, slow = 0, frames = 0, level = 0, shadows = 1, drawn = false, running = true, lastY = -1;
  function mix(a, b, t) { return a + (b - a) * t; }
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function camera(y, p, d) {
    var dist = H / 2 / Math.tan(FOV / 2) * d, e = [Math.sin(y) * Math.cos(p) * dist, Math.sin(p) * dist, Math.cos(y) * Math.cos(p) * dist];
    cam.eye = e; cam.view = look(e, [0, 0, 0]); cam.vp = mul(persp(FOV, vw / vh, 10, dist * 3 + 200), cam.view);
  }
  // The rows and columns that can be seen, or can throw a shadow on something that is seen. hi: the highest a block can stand now.
  var part = [0, 0, 0, 0];
  function visible(hi) {
    var b = [1e9, -1e9, 1e9, -1e9], t = Math.tan(FOV / 2), v = cam.view, e = cam.eye, all = e[2] <= hi + 1;
    for (var i = 0; i < 8; i++) {
      var x = (i & 1 ? 1 : -1) * t * vw / vh, y = (i & 2 ? 1 : -1) * t, d = [0, 1, 2].map(function (n) { return v[n * 4] * x + v[n * 4 + 1] * y - v[n * 4 + 2]; });
      if (d[2] > -.05) { all = true; break; }
      var k = ((i & 4 ? hi : -DEPTH - 3) - e[2]) / d[2], X = e[0] + d[0] * k, Y = e[1] + d[1] * k;
      b = [Math.min(b[0], X), Math.max(b[1], X), Math.min(b[2], Y), Math.max(b[3], Y)];
    }
    if (all) { part = [0, 0, C, R]; return; }
    var far = (hi + DEPTH + 3) / SUN[2]; b[0] += SUN[0] * far; b[3] += SUN[1] * far;
    var x0 = Math.min(C - 1, Math.max(0, Math.floor(b[0] + C / 2) - 2)), y0 = Math.min(R - 1, Math.max(0, Math.floor(b[2] + R / 2) - 2));
    part = [x0, y0, Math.max(1, Math.min(C, Math.ceil(b[1] + C / 2) + 2) - x0), Math.max(1, Math.min(R, Math.ceil(b[3] + R / 2) + 2) - y0)];
  }
  function work() {                              // one point per block: its place, size, turn and colours for this frame
    var u = state.u;
    gl.useProgram(state.p); gl.bindVertexArray(points);
    gl.uniform2i(u.uGrid, C, R); gl.uniform3i(u.uPart, part[0], part[1], part[2]); gl.uniformMatrix4fv(u.uVP, false, cam.vp); gl.uniform1i(u.uA, 0); gl.uniform1i(u.uB, 1);
    gl.uniform1f(u.uEdge, st.edge); gl.uniform1f(u.uRadial, st.radial); gl.uniform1f(u.uOnly, st.only); gl.uniform1f(u.uTime, now); gl.uniform4fv(u.uHot, st.hot);
    gl.uniform1f(u.uSwell, calm ? 0 : st.swell); gl.uniform3f(u.uPtr, ptr.x, ptr.y, ptr.z); gl.uniform3fv(u.uShock, [].concat.apply([], shocks));
    gl.enable(gl.RASTERIZER_DISCARD); gl.bindTransformFeedback(gl.TRANSFORM_FEEDBACK, feedback); gl.bindBufferBase(gl.TRANSFORM_FEEDBACK_BUFFER, 0, blocks);
    gl.beginTransformFeedback(gl.POINTS); gl.drawArrays(gl.POINTS, 0, part[2] * part[3]); gl.endTransformFeedback();
    gl.bindBufferBase(gl.TRANSFORM_FEEDBACK_BUFFER, 0, null); gl.bindTransformFeedback(gl.TRANSFORM_FEEDBACK, null); gl.disable(gl.RASTERIZER_DISCARD);
    gl.bindVertexArray(vao);
  }
  function draw(pr, eye) {
    var u = pr.u;
    gl.useProgram(pr.p);
    gl.uniform2i(u.uGrid, C, R); gl.uniform3i(u.uPart, part[0], part[1], part[2]); gl.uniformMatrix4fv(u.uVP, false, cam.vp); gl.uniformMatrix4fv(u.uLight, false, light); gl.uniform4fv(u.uEye, eye);
    if (u.uShadow) { gl.uniform1i(u.uShadow, 2); gl.uniform3fv(u.uSun, SUN); gl.uniform3fv(u.uTint, st.tint); gl.uniform1f(u.uShadowOn, shadows); }
    gl.drawElementsInstanced(gl.TRIANGLES, 18, gl.UNSIGNED_BYTE, 0, part[2] * part[3]);
  }
  var st = {}, busy = true;
  var awake = 0;
  function wake(ms) { awake = Math.max(awake, performance.now() + (ms || 1500)); }
  function frame(ms) {
    if (!running) return;
    requestAnimationFrame(frame);
    if (start === null) start = ms;
    if (calm && drawn && !dirty && lastY === scrollY) { last = ms; return; }   // nothing moves: draw nothing
    if (lastY !== scrollY || dirty) wake();
    busy = ms < awake || now < 104;
    if (!busy && ms - last < 30) return;                                       // only the slow swell is left: 30 frames a second are enough
    dirty = false; lastY = scrollY;
    var dt = Math.min(.1, (ms - last) / 1000); last = ms; now = (ms - start) / 1000 + 100;
    render(dt);
  }
  function render(dt) {
    // which arrangements are on screen? at most two: the one leaving at the top and the one arriving from below
    var on = []; scenes.forEach(function (s) { s.r = s.el.getBoundingClientRect(); if (s.r.top < vh && s.r.bottom > 0) { build(s); on.push(s); } });
    on.forEach(function (s) { if (s.labels.length) s.boxTop = s.box.getBoundingClientRect().top; });   // read everything before anything is written
    if (!on.length) { frames = 0; return; }
    var A = on[0], B = on[on.length - 1], i = scenes.indexOf(A), edge = -3, radial = 0, k = 0, intro = now - 100;
    if (A !== B) { k = Math.min(1, Math.max(0, 1 - B.r.top / vh)); edge = -1 + k * 2.75; if (calm) edge = B.r.top < vh / 2 ? 3 : -3; }
    var cy = A.cam[0], cp = A.cam[1], cd = A.cam[2], sw = A.swell || .32, along = Math.min(1, Math.max(0, -A.r.top / Math.max(1, A.r.height - vh)));
    if (A.drift) cy += A.drift * along; else if (i === 0) { var a0 = Math.min(1, Math.max(0, -A.r.top / vh)); cp += a0 * -.38; cd -= a0 * .12; }
    if (A !== B) { var e = k * k * (3 - 2 * k); cy = mix(cy, B.cam[0], e); cp = mix(cp, B.cam[1], e); cd = mix(cd, B.cam[2], e) - Math.sin(3.14 * e) * .1; sw = mix(sw, B.swell || .32, e); }
    var only = 0;
    on.forEach(function (s) {                      // how far each study on screen has been told, 0..1
      if (!s.pre) return;
      var to = calm ? 1 : Math.min(1, Math.max(0, (Math.min(1, Math.max(0, -s.r.top / Math.max(1, s.r.height - vh))) - .1) / .5));
      s.k = s.k === undefined || calm ? to : s.k + (to - s.k) * (1 - Math.exp(-dt * 7)); if (Math.abs(to - s.k) < .002) s.k = to;
      if (s.k > .6) s.el.classList.add('told');
    });
    if (A === B && A.pre && A.k < 1) { only = 1; edge = -1 + A.k * 2.75; }
    var tex = [A === B && A.pre && A.k < 1 ? A.pre.tex : A.tex, A !== B && B.pre && B.k < 1 ? B.pre.tex : B.tex], tint = [0, 1, 2].map(function (c) { return mix(A.bg[c], B.bg[c], k) / 255; });
    if (!calm && intro < 2.03 && i === 0 && A === B) {      // arrival: the paper turns over from the centre and the camera swings up
      var q = Math.min(1, intro / 1.9), z = 1 - Math.pow(1 - q, 4);
      radial = 1; edge = Math.max(0, (intro - .1) / 1.65); tex = [blank.tex, A.tex]; cp += (1 - z) * -.62; cy += (1 - z) * -.5; cd -= (1 - z) * .42; tint = [.45, .5, .9];
    }
    if (calm) { cy *= .5; cp *= .6; }
    var g = 1 - Math.exp(-dt * 5);
    ptr.sx += (ptr.nx - ptr.sx) * g; ptr.sy += (ptr.ny - ptr.sy) * g;
    if (cam.y === undefined || calm || radial) { cam.y = cy; cam.p = cp; cam.d = cd; }
    var f = 1 - Math.exp(-dt * 9); cam.y += (cy - cam.y) * f; cam.p += (cp - cam.p) * f; cam.d += (cd - cam.d) * f;
    camera(cam.y + ptr.sx * .07, cam.p - ptr.sy * .05, cam.d);
    if (ptr.cx !== undefined) { var w = onWall(ptr.cx, ptr.cy), m = 1 - Math.exp(-dt * 11); ptr.x += (w[0] - ptr.x) * m; ptr.y += (w[1] - ptr.y) * m; ptr.z += (ptr.tz - ptr.z) * g; }
    st = { hot: A.bg === INK || A.bg === BLUE && !A.at ? [1, .29, .18, 1] : [1, 1, 1, .3], edge: edge, radial: radial, only: only, swell: sw, tint: tint };

    gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex[0]); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, tex[1]);
    gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, null);
    var moving = radial || only || A !== B, kick = 6.5 * ptr.z;
    shocks.forEach(function (s) { if (now - s[2] < 4) kick += 11; });
    visible(Math.max(A.hi, B.hi, A.pre ? A.pre.hi : 0, B.pre ? B.pre.hi : 0) + 2 * sw + kick + (moving ? 75 : 1));
    work();
    if (shadows) { gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.viewport(0, 0, 2048, 2048); gl.clear(gl.DEPTH_BUFFER_BIT); draw(depth, SUN.concat(0)); gl.bindFramebuffer(gl.FRAMEBUFFER, null); }
    gl.bindTexture(gl.TEXTURE_2D, shadowTex);
    gl.viewport(0, 0, canvas.width, canvas.height); gl.clearColor(tint[0], tint[1], tint[2], 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); draw(main, cam.eye.concat(1));

    // labels stand on the wall: project their cell to the screen
    scenes.forEach(function (s) {
      if (!s.labels.length) return;
      var o = on.indexOf(s) < 0 ? 0 : s === B && A !== B ? Math.max(0, k * 2.6 - 1.6) : A !== B ? Math.max(0, 1 - k * 3) : 1;
      var top = o ? s.boxTop : 0;   // the wall is fixed but the section scrolls: take that out, so labels stay on their blocks
      s.labels.forEach(function (l, j) {
        var late = s.el.dataset.wall === 'cost' && !s.nums[j] ? Math.min(1, Math.max(0, s.k * 6 - 5)) : 1;   // this note would sit on the numbers while the bars are level
        var op = o * late; if (l._op !== op) l.style.opacity = l._op = op; if (!o) return;
        var n = s.nums[j], p0 = s.pre.at[j], q = Math.min(1, Math.max(0, s.k * 1.5 - .25)), p = [0, 1, 2].map(function (i) { return mix(p0[i], s.at[j][i], q); });
        if (n) { var str = q === 1 ? n.full : mix(s.from, n.to, q).toFixed(n.d) + n.full.replace(/^[\d.]+/, ''); if (n.now !== str) n.b.textContent = n.now = str; }
        var x = p[0] - W / 2, y = H / 2 - p[1], z = p[2], v = cam.vp, w = v[3] * x + v[7] * y + v[11] * z + v[15];
        var X = (v[0] * x + v[4] * y + v[8] * z + v[12]) / w, Y = (v[1] * x + v[5] * y + v[9] * z + v[13]) / w;
        l.style.transform = 'translate(' + ((X * .5 + .5) * vw).toFixed(1) + 'px,' + ((.5 - Y * .5) * vh - top).toFixed(1) + 'px) translateY(-100%)';
      });
    });
    var gone = A !== B ? k : A.pre && !wide ? Math.max(0, 1 - A.r.bottom / vh) : 0;   // on a phone the text would slide over the blocks
    if (gone && A.text) A.text.style.opacity = Math.max(0, 1 - gone * (wide ? 2.2 : 4)); else if (A.text) A.text.style.opacity = '';
    if (B !== A && B.text) B.text.style.opacity = '';
    if (!drawn) { drawn = true; root.classList.add('walled'); }

    // a slow machine gets fewer pixels first, then fewer blocks, then no shadows; the level is kept for the visit
    if (busy && ++frames > 12) slow = slow * .9 + (dt > .034 ? .1 : 0);
    if (slow > .7 && level < 4) { slow = 0; frames = 0; do level++; while (level === 1 && dpr <= 1.25 || level === 2 && dpr <= 1); lower(); try { sessionStorage.setItem('wall', level); } catch (e) {} }
  }
  function lower() {
    var few = coarse; dpr = Math.min(dpr, level > 1 ? 1 : level ? 1.25 : 9); coarse = level > 2; shadows = level > 3 ? 0 : 1;
    if (coarse !== few) layout(); else { canvas.width = Math.round(vw * dpr); canvas.height = Math.round(vh * dpr); }
  }
  function begin() {
  try { level = +sessionStorage.getItem('wall') || 0; } catch (e) {}
  if (level) { dpr = Math.min(dpr, level > 1 ? 1 : 1.25); coarse = level > 2; shadows = level > 3 ? 0 : 1; }
  layout();
  var rs; addEventListener('resize', function () {   // phones fire this when the address bar moves: only a real change rebuilds the wall
    clearTimeout(rs); rs = setTimeout(function () { if (canvas.clientWidth !== vw || Math.abs(canvas.clientHeight - vh) > 1) layout(); }, 150);
  });
  document.addEventListener('visibilitychange', function () { running = !document.hidden; if (running) { last = performance.now(); requestAnimationFrame(frame); } });
  canvas.addEventListener('webglcontextlost', function () { running = false; root.classList.remove('walled'); });
  // for screenshots and recordings: stop the clock and draw one chosen moment
  window.__wall = { render: function (t, dt) { running = false; now = t + 100; last = 0; render(dt || .016); }, stop: function () { running = false; } };
  requestAnimationFrame(frame);
  }
  setTimeout(function wait() {
    if (parallel && ![state, main, depth].every(function (q) { return gl.getProgramParameter(q.p, parallel.COMPLETION_STATUS_KHR); })) { setTimeout(wait, 8); return; }
    try { [state, main, depth].forEach(check); } catch (e) { console.warn(e); return; }
    begin();
  }, 0);
})();
