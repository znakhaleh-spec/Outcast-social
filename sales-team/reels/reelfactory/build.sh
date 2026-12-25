#!/bin/bash
# build.sh preview|render <name..>   (needs https://github.com/saitec/reelfactory in $RF, npm ci done)
D=$(cd "$(dirname "$0")" && pwd); RF=${RF:-/home/user/saitec/reelfactory}; M=$1; shift
one(){ n=$1; J=$RF/jobs/oc-$n; mkdir -p $J/scene/img; cp $D/kit.js $J/scene/; cp $D/scenes/$n.js $J/scene/scene.js; cp $D/scenes/$n.json $J/scene/audio.json; cp $D/img/*.png $J/scene/img/
 DUR=$(grep -oE "^scene\(([0-9.]+)|DUR=([0-9.]+)" $D/scenes/$n.js | grep -oE "[0-9.]+" | head -1); TY=""; grep -q "^import" $D/scenes/$n.js && TY='type="module"'
 node -e '
const fs=require("fs"),[,j,d,ty]=process.argv,r=f=>fs.readFileSync(f,"utf8");
fs.writeFileSync(j+"/scene/index.html",`<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><link rel="stylesheet" href="./lib/fonts/fonts.css"/><script src="./lib/vendor/gsap.min.js"></script><script src="./lib/runtime/scene.js"></script><style>html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}#root{position:relative;width:1080px;height:1920px;overflow:hidden}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="${d}" data-fps="30" data-width="1080" data-height="1920"></div><script>`+r(j+"/scene/kit.js")+"</script><script "+ty+">"+r(j+"/scene/scene.js")+"</script></body></html>");fs.rmSync(j+"/scene/kit.js");fs.rmSync(j+"/scene/scene.js")' "$J" "$DUR" "$TY"
 cd $J; if [ $M = preview ]; then node $RF/engine/preview.mjs scene -o preview.jpg; else node $RF/engine/render.mjs scene -o out.mp4; fi; }
export -f one; export D RF M; printf '%s\n' "$@" | xargs -P 2 -I{} bash -c 'one {} > /tmp/oc-{}.log 2>&1; echo "{}: $?"'
