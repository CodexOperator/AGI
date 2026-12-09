#!/bin/sh
# boxwake-reprompt.t.sh: the RE-PROMPT of agi-boxwake@.service (engine-root.md; belam 03:2xZ 12-09, council 3/3 03:31-03:38Z): while the SAME unread set stays unread the loop types 'mail: box read' again after g ticks, g = R for the first K re-prompts, then doubling per re-prompt up to C, never stopping; a new id or an empty set resets the count. sh + sed + grep on a TREE, no git, no network, no root, no systemd, 0 USD.
# ROOT=<tree> (or $1) = the tree whose .agi/nodes/.geometry/engine*.md is read; UNIT_FILE=<file> tests a MUTATED copy of the `### agi-boxwake@.service` fenced body.
# The ExecStart body is run the way systemd hands it to sh: %t -> the lane's run dir, %i -> alive, %% -> % (a lane that ran the raw sect text would pass bytes systemd breaks; self-perpetuating 03:31:28Z CHANGE 1).
# CLOCK: `sleep` is a stub. `sleep 5` (the loop's tick) advances $T/tick and runs that tick's schedule lines; `sleep 1` (the pause inside a typing) records one typing at the current tick. So a row reads typings by TICK, never by wall clock. git and box are stubs too (refs fingerprint, unread lines, box i's exit status).
# SCALE: rows r1/r2/r4/r5 replace the literal 'R=120;C=4320;K=3;' with 'R=4;C=16;K=3;' (asserted present once by r0), so a row runs ~100 ticks, not 6 h.
# r0 the unit's constants are exactly R=120 (600 s of 5 s ticks), C=4320 (6 h), K=3, once.
# r1 one unread id, never read: the typings' gaps are R R R 2R 4R C C ... (the back-off after K, capped, never stopping). Mutants: stop-at-K (no typing after K re-prompts) and no-cap (the gap passes C) must each RED r1.
# r2 the set read empty, then a NEW id: one normal wake and a FRESH count (gaps R R R 2R again). Mutant no-reset (the new-id and empty branches keep j and g) must RED r2.
# r3 the unit text holds no '${' and no '%' other than %t, %i, %% (systemd substitutes both). Mutant a 'date +%s' clock must RED r3.
# r4 box i failing (exit 1) while mail is unread: ONE 'box i failing' log line, no typing while it fails, ONE 'box i ok' line after, and the count NOT reset (the next re-prompt is 're 2', no second 'new').
# r5 the log is cut to its last 200 lines.
# r6 (self-perpetuating ROW 2) a NEW id while the old id stays unread (no empty read between): one wake, then gaps R R R 2R, a fresh count from the new-id branch alone. Mutant: the new-id branch keeps j must RED r6. r4 also counts ' re 1 ' once (ROW 1: a count reset on a failing box i would type 're 1' again).
# a1 (alive 07:47:51Z) a typing the pane fifo refuses is logged FAILED, never as a typing ('new' / 're N gap'). Mutant: the old 'ty;lg "new ' shape must RED a1.
# The expansion maps %% FIRST (to a placeholder), then %t and %i, as systemd does (self-perpetuating NIT 1: a '%%t' must stay '%t').
R0=${ROOT:-${1:-$(cd "$(dirname "$0")/../../.." && pwd)}};G=$R0/.agi/nodes/.geometry;f=0;T=$(mktemp -d);trap 'rm -rf $T' 0
sect(){ cat $G/engine*.md|sed -n "/^###* $1 /,/^###* /{/^~~~/,/^~~~/{//!p}}";}
ok(){ if eval "$2";then echo "ok $1";else echo "FAIL $1";f=$((f+1));fi;}
sect agi-boxwake@.service>$T/u;[ -z "$UNIT_FILE" ]||cp "$UNIT_FILE" $T/u
XS=$(sed -n "s/^ExecStart=sh -c '\(.*\)'\$/\1/p" $T/u);[ -n "$XS" ]||{ echo "FAIL extract: wake unit $(wc -c<$T/u) B, no ExecStart body";exit 99;}
mkdir -p $T/bin $T/run/agi-alive $T/hm
cat >$T/bin/sleep <<EOF
#!/bin/sh
[ "\$1" = 1 ]&&{ cat $T/tick>>$T/typings;exit 0;}
n=\$((\$(cat $T/tick)+1));echo \$n >$T/tick
grep "^\$n " $T/sched|cut -d' ' -f2-|while IFS= read -r c;do eval "\$c";done
[ \$n -ge \$(cat $T/max) ]&&kill -TERM \$PPID
exit 0
EOF
cat >$T/bin/git <<EOF
#!/bin/sh
[ "\$1" = for-each-ref ]&&{ cat $T/refs;exit 0;};exit 1
EOF
cat >$T/bin/box <<EOF
#!/bin/sh
[ "\$1" = i ]||exit 2;cat $T/unread;exit \$(cat $T/boxrc)
EOF
chmod +x $T/bin/*
# run BODY MAX SCHED: one loop run from tick 0 to MAX; the schedule lines are 'TICK shell-command'
run(){ echo 0 >$T/tick;echo "$2" >$T/max;printf '%s\n' "$3">$T/sched;: >$T/typings;: >$T/refs;: >$T/unread;echo 0 >$T/boxrc;rm -f $T/hm/boxwake.log $T/hm/boxwake.log.f;mkdir -p $T/run/agi-alive;[ -n "$4" ]&&cp "$4" $T/hm/boxwake.log
 b=$(printf '%s' "$1"|sed "s,%%,@PCT@,g;s,%t,$T/run,g;s,%i,alive,g;s,@PCT@,%,g")
 (cd $T&&env HOME=$T/hm AGI_POST=alive PATH=$T/bin:$PATH sh -c 'timeout 120 sh -c "$0";:' "$b" >$T/out 2>&1);}
gaps(){ awk 'NR>1{printf "%s ",$1-p}{p=$1}' $T/typings|sed 's/ $//';}
sc(){ printf '%s' "$1"|sed 's/R=120;C=4320;K=3;/R=4;C=16;K=3;/';}
# mut BODY OLD NEW: the body with OLD replaced once; an OLD that is not there exactly once prints MUTANT-MISS (a vacuous mutant is a red, not a pass)
mut(){ python3 -I -c 'import sys
b,o,n=sys.argv[1:4]
print(b.replace(o,n) if b.count(o)==1 else "MUTANT-MISS")' "$1" "$2" "$3";}
A1='1 echo "belam A1" >'$T'/unread;echo r1 >'$T'/refs'
# ---- r0
nc=$(printf '%s' "$XS"|grep -o 'R=120;C=4320;K=3;'|wc -l|tr -d ' ')
ok "r0-constants-R600s-C6h-K3 the ExecStart sets 'R=120;C=4320;K=3;' $nc time(s) (want 1: 120 ticks of 5 s = 600 s, 4320 = 6 h)" '[ "$nc" = 1 ]'
# ---- r1 + mutants
r1(){ run "$(sc "$1")" 110 "$A1";gaps;}
g1=$(r1 "$XS");n1=$(grep -c . $T/typings)
ok "r1-same-set-backs-off-and-never-stops gaps between typings [$g1] (want 4 4 4 8 16 16 16 ... at R=4 C=16 K=3), $n1 typings in 110 ticks" 'case "$g1" in "4 4 4 8 16 16 16"*)true;;*)false;;esac'
m=$(mut "$XS" 'elif [ $t -ge $g ];then' 'elif [ $t -ge $g ]&&[ $j -lt $K ];then');gm=$(r1 "$m")
ok "r1-mutant-stop-at-K-is-red a loop that stops after K re-prompts types gaps [$gm] (want NOT the r1 shape)" '[ "$m" != MUTANT-MISS ]&&case "$gm" in "4 4 4 8 16 16 16"*)false;;*)true;;esac'
m=$(mut "$XS" '[ $g -gt $C ]&&g=$C;' ':;');gm=$(r1 "$m")
ok "r1-mutant-no-cap-is-red a loop with no cap types gaps [$gm] (want NOT the r1 shape: 32 after 16)" '[ "$m" != MUTANT-MISS ]&&case "$gm" in "4 4 4 8 16 16 16"*)false;;*)true;;esac'
# ---- r2 + mutant
S2="$A1
30 : >$T/unread;echo r2 >$T/refs
40 echo \"belam B1\" >$T/unread;echo r3 >$T/refs"
r2(){ run "$(sc "$1")" 70 "$S2";awk '$1>=40' $T/typings>$T/t2;awk 'NR>1{printf "%s ",$1-p}{p=$1}' $T/t2|sed 's/ $//';}
g2=$(r2 "$XS");f2=$(awk '$1>=40' $T/typings|head -1)
ok "r2-empty-then-new-id-fresh-count after the read (tick 30) and a new id (tick 40): first typing at tick $f2 (want 40), then gaps [$g2] (want 4 4 4 8: a fresh count)" '[ "$f2" = 40 ]&&case "$g2" in "4 4 4 8"*)true;;*)false;;esac'
m=$(printf '%s' "$XS"|python3 -I -c 'import sys
b=sys.stdin.read();o="t=0;j=0;g=$R;elif"
print(b.replace(o,"t=0;elif") if b.count(o)==2 else "MUTANT-MISS")');gm=$(r2 "$m")
ok "r2-mutant-no-reset-is-red a loop that keeps j and g over the read and the new id types gaps [$gm] after tick 40 (want NOT 4 4 4 8)" '[ "$m" != MUTANT-MISS ]&&case "$gm" in "4 4 4 8"*)false;;*)true;;esac'
# ---- r3 + mutant
lint(){ printf '%s' "$1"|grep -c '\${';printf '%s' "$1"|grep -o '%.'|grep -cvE '^%[ti%]$';}
l3=$(lint "$(grep '^ExecStart=' $T/u)"|tr '\n' ' ')
ok "r3-no-brace-no-stray-percent the ExecStart holds [\${ count, stray % count] = [$l3] (want 0 0: systemd substitutes \${X} and reads every % as a specifier)" '[ "$l3" = "0 0 " ]'
m=$(mut "$XS" 't=$((t+1));' 't=$(date +%s);');lm=$(lint "$m"|tr '\n' ' ')
ok "r3-mutant-date-clock-is-red a 'date +%s' clock lints [$lm] (want a non-zero stray %)" '[ "$m" != MUTANT-MISS ]&&[ "$lm" != "0 0 " ]'
# ---- r4
S4="$A1
6 echo 1 >$T/boxrc
20 echo 0 >$T/boxrc"
run "$(sc "$XS")" 40 "$S4";lf=$(grep -c 'box i failing rc=1' $T/hm/boxwake.log);lo=$(grep -c 'box i ok' $T/hm/boxwake.log);nw=$(grep -c ' new ' $T/hm/boxwake.log);tw=$(awk '$1>=6&&$1<20' $T/typings|wc -l|tr -d ' ');r2l=$(grep -c ' re 2 gap 4:' $T/hm/boxwake.log);r1l=$(grep -c ' re 1 ' $T/hm/boxwake.log)
ok "r4-box-i-failing-logged-once-no-typing-count-kept failing lines $lf (want 1), ok lines $lo (want 1), typings while failing (ticks 6-19) $tw (want 0), 'new' lines $nw (want 1), a 're 2 gap 4' line $r2l (want 1) and ' re 1 ' lines $r1l (want 1: a count reset on the failure would type 're 1' again; self-perpetuating ROW 1)" '[ "$lf" = 1 ]&&[ "$lo" = 1 ]&&[ "$tw" = 0 ]&&[ "$nw" = 1 ]&&[ "$r2l" = 1 ]&&[ "$r1l" = 1 ]'
# ---- r5
i=0;: >$T/pre;while [ $i -lt 250 ];do echo "old $i">>$T/pre;i=$((i+1));done
run "$(sc "$XS")" 12 "$A1" $T/pre;nl=$(wc -l <$T/hm/boxwake.log|tr -d ' ');ln=$(tail -n 1 $T/hm/boxwake.log|grep -c ' re 2 gap 4:')
ok "r5-log-cut-to-200-lines a 250-line log after a run holds $nl lines (want 200), its last line the run's newest ('re 2 gap 4': $ln, want 1)" '[ "$nl" = 200 ]&&[ "$ln" = 1 ]'
# ---- r6 + mutant
S6="$A1
30 printf 'belam A1\\nbelam B1\\n' >$T/unread;echo r6 >$T/refs"
r6(){ run "$(sc "$1")" 60 "$S6";awk '$1>=30' $T/typings>$T/t6;awk 'NR>1{printf "%s ",$1-p}{p=$1}' $T/t6|sed 's/ $//';}
g6=$(r6 "$XS");f6=$(head -1 $T/t6)
ok "r6-new-id-while-old-unread-fresh-count B1 added at tick 30 beside the unread A1: first typing at tick $f6 (want 30), then gaps [$g6] (want 4 4 4 8)" '[ "$f6" = 30 ]&&case "$g6" in "4 4 4 8"*)true;;*)false;;esac'
m=$(mut "$XS" 't=0;j=0;g=$R;elif [ -z' 't=0;g=$R;elif [ -z');gm=$(r6 "$m")
ok "r6-mutant-new-id-keeps-j-is-red a new-id branch that keeps j types gaps [$gm] after tick 30 (want NOT 4 4 4 8)" '[ "$m" != MUTANT-MISS ]&&case "$gm" in "4 4 4 8"*)false;;*)true;;esac'
# ---- a1 + mutant
S1="$A1
1 rm -rf $T/run/agi-alive"
a1(){ run "$(sc "$1")" 30 "$S1";ta=$(grep -c . $T/typings);fl=$(grep -c ' FAILED \(new\|re\) ' $T/hm/boxwake.log);cl=$(grep -v ' FAILED ' $T/hm/boxwake.log|grep -c ' new \| re [0-9]');}
a1 "$XS"
ok "a1-a-refused-typing-is-logged-FAILED the fifo's dir removed at tick 1, one unread id, 30 ticks: typings $ta (want 0), FAILED lines $fl (want >= 1), lines claiming a typing $cl (want 0)" '[ "$ta" = 0 ]&&[ "$fl" -ge 1 ]&&[ "$cl" = 0 ]'
m=$(mut "$XS" 'ty&&m=new||m="FAILED new";lg "$m ' 'ty;lg "new ');a1 "$m"
ok "a1-mutant-unread-rc-is-red the old 'ty;lg \"new ' shape logs $cl line(s) claiming a typing with $ta typings (want >= 1 claim: RED)" '[ "$m" != MUTANT-MISS ]&&[ "$cl" -ge 1 ]'
echo "boxwake-reprompt: $f FAIL"
exit $f
