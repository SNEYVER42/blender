#!/bin/bash
# deneme: dene.sh '<is.json içeriği>' → GitHub'da çizer, bitince cikti/ güncellenir
cd "$(dirname "$0")"; echo "$1" > kutu/is.json; git add -A; git commit -qm "Çizim: ${2:-deneme}"; git pull -q --rebase; git push -q; sleep 9
R=$(gh run list -R SNEYVER42/blender -w kutu -L 1 --json databaseId -q '.[0].databaseId'); echo "run $R"
timeout ${3:-540} gh run watch $R -R SNEYVER42/blender --exit-status -i 15 >/dev/null 2>&1; gh run view $R -R SNEYVER42/blender --json status,conclusion -q '.status+" "+.conclusion'; git pull -q --rebase
