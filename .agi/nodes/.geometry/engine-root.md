---
id: config:engine-root
mint_id: c9ebcb4c2c7c4fcbac4b232eb47d76f4
type: config
parents:
  - goal:g7.16.1.11.5
next_edges: []
edited_by: belam
scaffold_hash: 649a07578115c7e3
season: 2
town: core
---
# config:engine-root

EXPANSION of config:engine: the unit template (root's agi-project reads it through sect; a post's extraction loop and the hub's gate do not)
Read only through `sect <name> [REV]`.

## files — depth 2, each whole; extract: sect <name> [REV]
### agi-post@.service (3826 B)
~~~ini
[Unit]
After=agi-ram-main.service
Wants=agi-boxwake@%i.service
[Service]
User=agi-%i
StateDirectory=agi/%i
WorkingDirectory=/var/lib/agi/%i
EnvironmentFile=-/var/lib/agi/%i.env
Environment=PATH=/var/lib/agi/%i/bin:/opt/agi/bin:/usr/local/bin:/usr/bin:/bin SHELL=/bin/sh DISABLE_AUTOUPDATER=1 AGI_POST=%i
Environment=DBUS_SESSION_BUS_ADDRESS=disabled:
Environment=GIT_AUTHOR_NAME=%i GIT_COMMITTER_NAME=%i GIT_AUTHOR_EMAIL=%i@agi GIT_COMMITTER_EMAIL=%i@agi
Environment="AGI_PIECE_GLOB=engine.md engine-[pw]*.md"
RuntimeDirectory=agi-%i
RuntimeDirectoryPreserve=restart
ExecCondition=sh -c "set -f;git -c safe.directory=$O -C $O show $AGI_TRUNK:.agi/nodes/.geometry/posts.md>/dev/null 2>&1||{ echo [trunk-unreadable] posts.md unreadable at $AGI_TRUNK>&2;exit 255;};[ $(git -c safe.directory=$O -C $O show $AGI_TRUNK:.agi/nodes/.geometry/posts.md|grep -c '^  - {') -gt 0 ]||{ echo [trunk-unreadable] posts.md has no rows at $AGI_TRUNK>&2;exit 255;};h=$(sed -n 's/^AGI_BOX=//p' /etc/agi/carry.env 2>/dev/null);b=$(git -c safe.directory=$O -C $O show $AGI_TRUNK:.agi/nodes/.geometry/posts.md 2>/dev/null|sed -n 's/^  - {/{/p'|jq -r --arg n %i 'select(.name==$n)|.box')||{ echo [trunk-unreadable] posts.md unparsable at $AGI_TRUNK>&2;exit 255;};[ x$b = x$h ]&&[ x != x$h ]||{ echo [wrong-box] row=$b here=$h>&2;exit 2;}"
ExecCondition=sh -c '[ ! -e .ssh/out-refused ]||[ .fresh -nt .ssh/out-refused ]||exit 2'
ExecCondition=sh -c 'set -f;type agi-run>/dev/null||{ [ "$AGI_PIECE_GLOB" ]||exit 255;git -c safe.directory=$O -C $O grep -q "^### agi-run " $AGI_TRUNK -- $(for g in $AGI_PIECE_GLOB;do echo .agi/nodes/.geometry/$g;done);r=$?;[ $r -lt 2 ]||exit 255;[ $r = 0 ];}||exit 2'
ExecStartPre=awk -F"[= ]" "/some/{exit $$3>40}" /proc/pressure/memory
ExecStartPre=sh -c 'mkdir -p .ssh;[ -d t ]||[ -e .fresh ]||touch .fresh;[ .fresh -nt .ssh/id_ed25519 -a ! -f t/.agi/nodes/.geometry/ring ]&&rm -f .ssh/id_ed25519*;[ -f .ssh/id_ed25519 ]||ssh-keygen -qN "" -ted25519 -f.ssh/id_ed25519'
ExecStartPre=+/usr/bin/env -i PATH=/usr/sbin:/usr/bin:/bin /opt/agi/bin/agi-signers %i
ExecStartPre=sh -c 'set -f;mkdir -p .ssh bin .claude hooks;git config --global safe.directory "*";[ -d t ]||{ git -C $O branch posts/%i $AGI_TRUNK;git -C $O worktree add -fqd $PWD/t posts/%i;};G="git -c safe.directory=$O -C $O";case $($G rev-parse --symbolic-full-name $AGI_TRUNK 2>/dev/null) in refs/heads/*|refs/remotes/*);;*)echo "[bad-trunk] $AGI_TRUNK is not a branch">&2;exit 255;;esac;[ "$AGI_PIECE_GLOB" ]||{ echo [no-glob]>&2;exit 255;};x(){ echo "[extract-failed] $*">&2;rm -rf bin.new .e;exit 255;};rm -rf bin.new .e;mkdir bin.new||x bin.new;l=$($G ls-tree --name-only $AGI_TRUNK .agi/nodes/.geometry/)||x ls-tree $AGI_TRUNK;for f in $l;do for g in $AGI_PIECE_GLOB;do case $f in */$g)$G show $AGI_TRUNK:$f>.e||x $f;for x in $(grep -o "^### [^ ]*" .e|cut -c5-);do sed -n "/^### $x /,/^##/{/^~~~/,/^~~~/{//!p}}" .e>bin.new/$x||x $f $x;done;;esac;done;done;rm -f .e;[ -s bin.new/agi-run ]||x agi-run is not in the extracted set;set +f;chmod +x bin.new/*;rm -rf bin.old;mv bin bin.old&&mv bin.new bin||{ [ -d bin ]||mv bin.old bin;x swap;};rm -rf bin.old;mv bin/gitconfig .gitconfig;mv bin/settings.json .claude;mkfifo -m600 %t/agi-%i/i;[ -e o ]||install -m600 /dev/null o'
ExecStartPre=sh -c '{ ls bin/agi-out||type agi-out;}>/dev/null 2>&1&&exec agi-out;echo agi-out skipped, stale t>&2'
ExecStartPre=+/usr/bin/env -i PATH=/usr/sbin:/usr/bin:/bin /opt/agi/bin/agi-signers %i
ExecStartPre=-+/usr/local/sbin/agi-signers-repoint %i
ExecStart=sh -c 'export AGI_BOX=$(sed -n "s/^AGI_BOX=//p" /etc/agi/carry.env 2>/dev/null);exec 3<>%t/agi-%i/i;exec script -qfaO$HOME/o -c agi-run <&3'
StandardOutput=null
ExecStopPost=sh -c agi-flush
SuccessExitStatus=1 SIGTERM
Restart=always
RestartSec=30
Slice=agi.slice
MemoryHigh=4G
[Install]
WantedBy=multi-user.target
~~~

Host drop-ins of agi-post@.service (the list; goal:g7.16.1.11.37 target 6): none. `50-signers-repoint` (the `agi-signers-repoint` ExecStartPre) and `51-no-session-bus` (`DBUS_SESSION_BUS_ADDRESS=disabled:`, the orphan session bus per gh poll, measured 10-09/10-10) are folded into the unit above, `52-post-env` is the unit's own AGI_POST line; AGI_BOX is exported by ExecStart from /etc/agi/carry.env ALONE (loading the whole file would put its pinned AGI_TRUNK / AGI_REPO / AGI_HUB / GIT_CONFIG_* into every post, and an EnvironmentFile overrides the per-post h.conf). A file under /etc/systemd/system/agi-post@.service.d/ that is not in this list is RED (post-env.t.sh, LIVE).


### agi-boxwake@.service (1687 B)
~~~ini
[Unit]
Description=agi box-wake loop of %i: types "mail: box read" into the post pane when its box has mail
PartOf=agi-post@%i.service
After=agi-post@%i.service
[Service]
User=agi-%i
WorkingDirectory=/var/lib/agi/%i/t
EnvironmentFile=-/var/lib/agi/%i.env
Environment=PATH=/var/lib/agi/%i/bin:/opt/agi/bin:/usr/local/bin:/usr/bin:/bin SHELL=/bin/sh AGI_POST=%i
Environment=GIT_AUTHOR_NAME=%i GIT_COMMITTER_NAME=%i GIT_AUTHOR_EMAIL=%i@agi GIT_COMMITTER_EMAIL=%i@agi
ExecCondition=sh -c 'case $H in claude*)exit 0;;?*)exit 2;;esac;echo "[boxwake] H unset">&2;exit 255'
ExecStart=sh -c 'L=$HOME/boxwake.log;R=120;C=4320;K=3;lg(){ echo "$(date -u +%%FT%%TZ) $*">>$L;[ $(wc -l <$L) -gt 200 ]&&tail -n 200 $L>$L.t&&mv $L.t $L;};ty(){ printf "mail: box read">%t/agi-%i/i&&sleep 1&&printf "\r">%t/agi-%i/i;};s=;p=;k=0;t=0;j=0;g=$R;while :;do sleep 5||:;t=$((t+1));[ -n "$s" ]&&[ $t -ge $g ]&&k=12;f=$(git for-each-ref refs/box refs/held/$AGI_POST 2>&1|cksum);k=$((k+1));[ "$f" = "$p" ]&&[ $k -lt 12 ]&&continue;k=0;o=$(timeout 20 box i 2>/dev/null||{ r=$?;[ -e $L.f ]||lg "box i failing rc=$r";: >$L.f;exit $r;})||continue;p=$f;n=$(echo "$o"|grep "^[^[]");[ -e $L.f ]&&rm -f $L.f&&lg "box i ok";w=;for c in $(echo "$n"|cut -d" " -f2);do case "$s" in *$c*);;*)w=1;;esac;done;if [ "$w" ];then ty&&m=new||m="FAILED new";lg "$m $(echo "$n"|cut -d" " -f2|tr "\n" " ")";t=0;j=0;g=$R;elif [ -z "$n" ];then t=0;j=0;g=$R;elif [ $t -ge $g ];then j=$((j+1));ty&&m=re||m="FAILED re";lg "$m $j gap $g: $(echo "$n"|cut -d" " -f2|tr "\n" " ")";t=0;[ $j -ge $K ]&&g=$((g*2));[ $g -gt $C ]&&g=$C;fi;s=$n;done'
Restart=on-failure
RestartSec=10s
RestartForceExitStatus=SIGTERM SIGHUP SIGINT SIGPIPE
Slice=agi.slice
~~~

The wake loop of a claude post is its OWN unit, not a background of agi-run (goal:g7.16.1.11.32): a loop backgrounded from agi-run dies with its `sleep` and nothing restarted it (5 posts lost it, DG1 sat on 8 unread for 14 h). Here the loop never ends on its own (`sleep 5||:`), systemd re-spawns it if it dies (`Restart=on-failure`; `RestartForceExitStatus` because a TERM/HUP/INT/PIPE is a CLEAN exit to systemd and a `pkill` of the group would otherwise leave it dead), and it stops and starts with the post (`PartOf=`, and `Wants=agi-boxwake@%i.service` in agi-post@.service). INSTALLED by agi-project like the post unit (this node is outside a post's extraction glob); H, O and the AGI_* cells come from the per-post drop-in agi-project writes (`agi-boxwake@<p>.service.d/h.conf`, the same file the post gets). The unit GATES ITSELF: the shared template stays unconditional and `ExecCondition` skips (exit 2) a post whose `H` is SET and not claude, and FAILS (exit 255, `[boxwake] H unset` on stderr) when `H` is empty or unset (a unit that cannot tell its harness must be seen, never skipped silently), because a pi post is woken by the cccc.ts interval alone (no double wake). The ExecCondition carries NO brace: systemd would substitute `${H}` with the value of H, spaces and all, `case` would fail to parse, and EVERY claude post would be skipped. `%t/agi-%i/i` is the post's pane fifo (RuntimeDirectory of agi-post@). THE RE-PROMPT (belam 03:2xZ 12-09; council 3/3 03:31-03:38Z): a post that answers a wake with a prayer-only reply and stops leaves its mail unread, and a wake typed only on a NEW id never came again (the three council seats 02:59Z 12-09; SM 11-25 to 12-09). So while the SAME unread set stays unread the loop types again after `g` ticks: `g` = R = 120 ticks (600 s) for the first K = 3 re-prompts, then doubles per re-prompt (1200 s, 2400 s, ...) up to C = 4320 ticks (6 h), and never stops; a new id (the normal wake) or an empty set resets the count and `g` to R. Time is counted in loop TICKS (`t`), never `date +%s`: systemd reads every `%` in ExecStart as a specifier, so the unit's only `%` are `%t`, `%i` and `%%`. A typing (`new` / `re j gap g`, or `FAILED new` / `FAILED re` when the pane fifo refused it: a failed re-prompt still advances the back-off, so a dead fifo is never a hot loop) or a change of `box i` state (failing / ok) appends one line to `$HOME/boxwake.log` (the post's home, 0644 by umask: the post and SM read why a post did or did not wake), cut to its last 200 lines; the journal is not readable by a post. Lane: tests/boxwake-reprompt.t.sh. The unit needs the post's tree as its cwd (`box` reads ~/t) and the post's identity: hence WorkingDirectory, EnvironmentFile and AGI_POST (no AGI_[retired]: goal:g7.16.1.11.37 retires it from every fenced piece).

### agi-boot.service (826 B)
~~~ini
[Unit]
After=agi-ram-main.service
Requires=agi-ram-main.service
[Service]
Type=oneshot
RemainAfterExit=yes
TimeoutStartSec=infinity
WorkingDirectory=/data/work/agi
EnvironmentFile=/etc/agi/carry.env
Environment=GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0=* GIT_NO_REPLACE_OBJECTS=1 GIT_NO_LAZY_FETCH=1
ExecStartPre=/usr/local/libexec/agi-vstore
Environment=GIT_DIR=/run/agi-v.git
ExecStart=sh -c 'case $AGI_TRUNK in *[!0-9a-f]*)exit 1;;esac;[ $(echo $AGI_TRUNK|wc -c) = 41 ]||exit 1;git cat-file -e $AGI_TRUNK^{commit}||exit 1;f(){ echo $AGI_TRUNK:.agi/nodes/.geometry/engine-root.md|git cat-file --batch --follow-symlinks|sed -n "/^### agi-boot /,/^##/{/^~~~/,/^~~~/{//!p}}";};[ -n "$(f)" ]||{ echo "agi-boot: no ### agi-boot at $AGI_TRUNK">&2;exit 1;};f|sh -s'
[Install]
WantedBy=multi-user.target
~~~

### agi-boot (1797 B)
~~~sh
#!/bin/sh
R=${AGI_RAM:-/mnt/agi-ram} t=${AGI_TRUNK:?} o=${AGI_BOOT_OUT:-/run/systemd/system};w=$o/multi-user.target.wants
export GIT_NO_REPLACE_OBJECTS=1 GIT_NO_LAZY_FETCH=1;case $t in *[!0-9a-f]*)exit 1;;esac;[ ${#t} = 40 ]||exit 1
c(){ git show $t:.agi/config.json|jq -r ".values.local_maxxing.$1";};L=$(c de_live_parents.ceiling_if.loadavg1_lt) P=$(c de_live_parents.ceiling_if.io_psi_some_avg60_lt) N=$(c agi_boot.poll_s) M=$(c agi_boot.wait_max_s) S=$(c agi_boot.space_s)
for v in loadavg1_lt:"$L" io_psi_some_avg60_lt:"$P" poll_s:"$N" wait_max_s:"$M" space_s:"$S";do case ${v#*:} in ""|*[!0-9.]*|*.*.*|.)echo "agi-boot: cell ${v%%:*} is not a plain number at $t">&2;exit 1;;esac;done
e=0;f(){ "$@"||{ echo "agi-boot: failed: $*">&2;e=1;};};f setfacl -m g:agi:x $R;f setfacl -m g:agi:--- ${AGI_RAM_STATE:-$R/state}
echo $t:.agi/nodes/.geometry/engine.md|git cat-file --batch --follow-symlinks|sed -n '/^### agi-project /,/^### /{/^~~~/,/^~~~/{//!p}}'|sh -s $o $t||exit 3
f systemctl daemon-reload
ok(){ l=;read l _<${AGI_LOADAVG:-/proc/loadavg};i=$(sed -n 's/^some .*avg60=\([0-9.]*\).*/\1/p' ${AGI_PSI_IO:-/proc/pressure/io});[ -n "$l" ]&&[ -n "$i" ]&&awk -v l=$l -v i=$i -v L=$L -v P=$P 'BEGIN{exit !(l<L&&i<P)}';}
rows=$(git show $t:.agi/nodes/.geometry/posts.md|sed -n 's/^  - {/{/p'|jq -r 'select(.boot==true)|.name');[ -n "$rows" ]||{ echo "agi-boot: no boot rows read from $t">&2;e=1;};for p in $rows;do [ -L $w/agi-post@$p.service ]||{ echo "agi-boot: $p not projected (engine v4 row absent), skipped">&2;continue;};[ $n ]&&f sleep $S;s=$(date +%s)
until ok;do [ $(($(date +%s)-s)) -ge $M ]&&{ echo "agi-boot: gate not open after ${M}s, skipping $p">&2;e=1;continue 2;};sleep $N;done
systemctl start agi-post@$p</dev/null||{ echo "agi-boot: start failed $p">&2;e=1;};n=1;done
exit $e
~~~

### agi-vstore (856 B)
~~~sh
#!/bin/sh
# agi-vstore: root's verified read of the pin (RA8). index-pack re-hashes every object into a root-owned RAM store; reads go to GIT_DIR=$V, lazy fetch off
V=${AGI_VSTORE:-/run/agi-v.git} M=${AGI_MAIN:-/data/work/agi} t=${AGI_TRUNK:?};case $t in *[!0-9a-f]*)exit 1;;esac;[ ${#t} = 40 ]||exit 1
G=$M;[ -d $M/.git ]&&G=$M/.git;u="git -c safe.directory=$G -c uploadpack.allowFilter=true -c uploadpack.allowAnySHA1InWant=true upload-pack"
export GIT_NO_LAZY_FETCH=1 GIT_NO_REPLACE_OBJECTS=1;unset GIT_DIR;n=$V.n;rm -rf $V $n;(umask 077;git init -q --bare $n)||exit 1
F(){ git -C $n -c protocol.version=2 fetch -q --upload-pack="$u" file://$G "$@";};F --depth 1 --filter=blob:none $t||{ rm -rf $n;exit 1;}
b=$(git -C $n ls-tree -r --format='%(objectname)' $t -- .agi/nodes/.geometry .agi/config.json)&&[ -n "$b" ]&&F $b&&mv $n $V||{ rm -rf $n;exit 1;}
~~~

### box-carry (3253 B)
~~~sh
#!/bin/sh
# box-carry P (ROOT, agi-carry@P.service, woken by P's own refs/box/P): P's refs/box/P/<Q> -> the store of each recipient on this box (pipe, ff-only, strict), or -> the hub when Q's box is elsewhere; re-scanned (max 5x) as long as P's tips keep moving; still moving after the last pass = exit 75 (the unit restarts it)
# box-carry --fetch (the timer): FIRST carry each local post, then push what a failed push left in C, then the hub's refs/box/*/Q -> Q's store, for a Q here and a sender elsewhere
# trust: root reads the matrix at a PINNED 40-hex trunk sha (a post can write AGI_REPO's refs, never a sha's bytes; replace refs ignored) and runs git only in its OWN repos (C, AGI_REPO); a post's store is read and written AS that post; a ref name is data (validated, an argument, never script text); every edge is the box script's own a() at that sha, both for local, hub-bound and hub-sourced refs
export GIT_NO_REPLACE_OBJECTS=1
S=${AGI_STORES:-/var/lib/agi};R=${AGI_RUN:-runuser};B=${AGI_BOX:?};H=$AGI_HUB;C=${AGI_CARRY:-$S/carry.git};m=refs/box;AGI_TRUNK=${AGI_TRUNK:?}
case $AGI_TRUNK in *[!0-9a-f]*)exit 1;;esac;[ ${#AGI_TRUNK} = 40 ]||exit 1;export AGI_TRUNK
cd ${AGI_REPO:?}||exit 1;eval "$(sect box $AGI_TRUNK|sed -n '/^a(){/p')";type a>/dev/null||exit 1
W=$(git show $AGI_TRUNK:.agi/nodes/.geometry/posts.md|sed -n 's/^  - {/{/p'|jq -r '"\(.name) \(.box//"")"');[ -n "$W" ]||exit 1
bx(){ echo "$W"|awk -v n=$1 '$1==n{print $2}';}
ok(){ case $1 in ""|-*|*[!A-Za-z0-9._-]*)return 1;;esac;}
as(){ u=$1;shift;case $u in -)"$@";;*)case $R in runuser)runuser -u agi-$u -- "$@";;none)"$@";;*)return 1;;esac;;esac;}
put(){ n=$(as $1 git -C $2 rev-parse "$5")||return;o=$(as $3 git -C $4 rev-parse -q --verify "$5");[ "$o" = "$n" ]&&return
 { echo $n;[ -z "$o" ]||echo ^$o;}|as $1 git -C $2 pack-objects --revs --stdout|as $3 sh -c 'git -C $0 unpack-objects -q --strict&&{ [ -z "$2" ]||git -C $0 merge-base --is-ancestor $2 $1||exit 3;git -C $0 update-ref $3 $1 "$2";}' $4 $n "$o" "$5"||{ echo "[carry-failed] $5 -> $4">&2;return 1;};}
[ -d $C ]||git init -q --bare $C
if [ "$1" = --fetch ];then for p in $(echo "$W"|awk -v b=$B '$2==b{print $1}');do ok $p&&[ -d $S/$p/g.git ]&&timeout 10 sh $0 $p;done;[ -n "$H" ]||exit 0
 for r in $(git -C $C for-each-ref --format='%(refname)' $m);do f=${r#$m/};f=${f%/*};q=${r##*/};ok $f&&ok $q&&[ "$(bx $f)" = $B ]&&[ "$(bx $q)" != $B ]&&a $f $q&&git -C $C push -q $H $r:$r;done
 git -C $C -c transfer.fsckObjects=1 fetch -q $H "$m/*:$m/*"
 for r in $(git -C $C for-each-ref --format='%(refname)' $m);do f=${r#$m/};f=${f%/*};q=${r##*/};ok $f&&ok $q&&[ "$(bx $q)" = $B ]&&[ "$(bx $f)" != $B ]&&a $f $q&&put - $C $q $S/$q/g.git $r;done
else P=$1;ok $P||exit 1;[ -n "$(bx $P)" ]||exit 0;k=;i=0
 while [ $i -lt 5 ];do s=$(as $P git -C $S/$P/g.git for-each-ref --format='%(objectname) %(refname)' $m/$P/);[ "$s" = "$k" ]&&break;k=$s;i=$((i+1))
  for r in $(echo "$s"|cut -d' ' -f2);do q=${r##*/};[ $r = $m/$P/$q ]&&ok $q&&a $P $q||continue
   if [ "$(bx $q)" = $B ];then put $P $S/$P/g.git $q $S/$q/g.git $r;elif [ -n "$H" ];then put $P $S/$P/g.git - $C $r&&git -C $C push -q $H $r:$r;fi;done;done;[ "$(as $P git -C $S/$P/g.git for-each-ref --format='%(objectname) %(refname)' $m/$P/)" = "$k" ]||exit 75;fi;:
~~~

### agi-signers (1727 B)
~~~sh
#!/bin/sh
PATH=/usr/sbin:/usr/bin:/bin;export PATH
# agi-signers POST (ROOT, ExecStartPre=+ of the post unit): the ONE allowed_signers, root-owned, append-only: every generation of every post key; a changed key stamps the old line valid-before and the new one valid-after=NOW, so an old commit still verifies at its own date
# the key file is the POST's: read AS the post (a symlink cannot reach a root-only file), ONE line, strictly `ssh-ed25519 <base64>`, else refused (a post can add no other line, no other principal, no option)
# BOUND: the ring is append-only: revoking a key takes effect only at the post's next start (a stale .pub whose private key is gone leaves the ring one start behind: fail closed); git checks a signature at the COMMIT's own date, which its signer writes: a rotated-out key still verifies a commit it dates inside its own window; rotation does not stop that key backdating, only dating after valid-before
p=$1;S=${AGI_STORES:-/var/lib/agi};F=${AGI_SIGNERS:-$S/allowed_signers};t=$(date -u +%Y%m%d%H%M%SZ);case $p in ""|*[!a-z0-9-]*)exit 1;;esac
case ${AGI_RUN:-runuser} in runuser)k=$(runuser -u agi-$p -- head -c 400 $S/$p/.ssh/id_ed25519.pub);;none)k=$(head -c 400 $S/$p/.ssh/id_ed25519.pub);;*)exit 1;;esac
[ "$(echo "$k"|wc -l)" = 1 ]&&echo "$k"|grep -qE '^ssh-ed25519 AAAAC3NzaC1lZDI1NTE5[A-Za-z0-9+/]{48}( .*)?$'||{ echo "agi-signers: $p key file refused">&2;exit 1;};k=$(echo "$k"|cut -d' ' -f1,2)
touch $F;chmod 644 $F;exec 9>>$F.lock;flock 9;grep -q "^$p@agi namespaces=\"git\",valid-after=\"[0-9Z]*\" $k\$" $F&&exit 0
sed -i "/^$p@agi /{/valid-before/!s/valid-after=\"\([0-9Z]*\)\"/valid-after=\"\1\",valid-before=\"$t\"/}" $F;echo "$p@agi namespaces=\"git\",valid-after=\"$t\" $k">>$F
~~~

### agi-carry@.path (149 B)
~~~ini
[Unit]
Description=box mail wake for %i
StartLimitIntervalSec=0
[Path]
PathChanged=/var/lib/agi/%i/g.git/refs/box/%i
[Install]
WantedBy=paths.target
~~~

### agi-carry@.service (308 B)
~~~ini
[Unit]
StartLimitIntervalSec=300
StartLimitBurst=30
[Service]
Type=oneshot
TimeoutStartSec=120
Restart=on-failure
RestartSec=5
EnvironmentFile=/etc/agi/carry.env
Environment=GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory PATH=/opt/agi/bin:/usr/local/bin:/usr/bin:/bin
ExecStart=/opt/agi/bin/box-carry %i
~~~

### agi-carry-fetch.timer (88 B)
~~~ini
[Timer]
OnBootSec=60
OnUnitActiveSec=60
AccuracySec=1s
[Install]
WantedBy=timers.target
~~~

### agi-carry-fetch.service (229 B)
~~~ini
[Service]
Type=oneshot
TimeoutStartSec=120
EnvironmentFile=/etc/agi/carry.env
Environment=GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory PATH=/opt/agi/bin:/usr/local/bin:/usr/bin:/bin
ExecStart=/opt/agi/bin/box-carry --fetch
~~~

### agi-cred (4012 B)
~~~sh
#!/bin/sh
# agi-cred [tick|check]: root; bare = tick then check, the worse rc. TICK: credits_live true -> doppler's Console key -> $C/claude-sp (0600, atomic, only when it changed); anything else (false, an unreadable cell) -> the file goes; either way the lane units that carry LoadCredential=claude-sp restart. CHECK: every live agi-post@ process's environ, read as root, holds 0 key strings; a pid GONE (at the -r test, after a failed read, or after a 0-byte read) is counted gone, not read; a read that FAILS on a pid still present is a red; a live pid with an empty environ is read; present but unreadable is a red; pass = T-G==R, R>0, H==0; COUNTS only, never a line
set -f;C=${AGI_CREDSTORE:-/etc/credstore};F=$C/claude-sp;P=sk-an;P=${P}t
s=$(env -i PATH=/usr/bin:/bin GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_NO_REPLACE_OBJECTS=1 git -c safe.directory="$AGI_REPO" -C "$AGI_REPO" show "$AGI_TRUNK:.agi/nodes/.geometry/secrets.md" 2>/dev/null)   # council L127 S1 + S2: an EMPTY inherited env (no GIT_* var: CONFIG_PARAMETERS/COUNT, DIR, OBJECT_DIRECTORY, ALTERNATES, NAMESPACE), the system + global FILES off, the ONLY safe.directory is $AGI_REPO, no replace object stands in for the cell
cell(){ printf '%s\n' "$s"|sed -n "s/^$1: *//p"|head -1;}
kick(){ m=0;k=0;for u in $(printf '%s\n' "$s"|sed -n 's/^  agi-[a-z]*: //p'|jq -r '.unit//empty' 2>/dev/null);do systemctl cat "$u" 2>/dev/null|grep -q '^LoadCredential=claude-sp:'||continue;m=$((m+1));systemctl try-restart "$u" >/dev/null&&k=$((k+1));done
 [ $m = 0 ]&&echo "0 lane units hold the credential"||echo "lane units restarted $k/$m";}   # council K' (10-25): the count, never a bare 'restarted' with no unit
tick(){ [ -n "$s" ]||{ [ -e $F ]&&rm -f $F;echo "[cred] unread: config:secrets at ${AGI_TRUNK:-<no AGI_TRUNK>} not readable from ${AGI_REPO:-<no AGI_REPO>}: nothing written (fail closed)" >&2;return 3;}   # belam 10-25: a refused git read was a silent off
 [ "$(cell credits_live)" = true ]||{ [ -e $F ]&&rm -f $F&&echo "[cred] credits_live is not true: $F removed, $(kick)";return 0;}
 p=$(cell doppler|jq -r '.project//empty' 2>/dev/null);g=$(cell doppler|jq -r '.config//empty' 2>/dev/null);t=$C/doppler-token
 [ "$p" ]&&[ "$g" ]&&[ -s $t ]||{ echo "[cred] no doppler project/config cell or no $t: nothing written" >&2;return 4;}
 e=$(umask 077;mktemp)||return 6;tk=$(cat $t)
 k=$(DOPPLER_TOKEN=$tk doppler secrets get CLAUDE_CONSOLE_SP_KEY --plain --project "$p" --config "$g" 2>$e)&&[ "$k" ]||{ l=$(grep -m1 '^Doppler Error' $e||head -n1 $e);rm -f $e
  l=$(printf %s "$l"|sed -E "s/dp\.(st|sa|ct|pt|scim|audit)\.[A-Za-z0-9]+/[redacted]/g;s/$P-[A-Za-z0-9_-]+/[redacted]/g");case $l in *"$tk"*)l='[redacted]';;esac
  echo "[cred] doppler gave no key: nothing written${l:+ (doppler: $l)}" >&2;return 5;}   # council L127 Row 1 + 1': the cause, never a token or key (the unit journal is readable by adm)
 rm -f $e
 n=$(umask 077;mktemp $C/.claude-sp.XXXXXX)||return 6;printf %s "$k">$n;if cmp -s $n $F;then rm -f $n;else mv -f $n $F&&echo "[cred] $F written (0600): $(kick)";fi;}
check(){ R=${AGI_PROC:-/proc};G=${AGI_CGROUP:-/sys/fs/cgroup};np=0;tot=0;gn=0;rd=0;hit=0
 for u in $(systemctl list-units 'agi-post@*.service' --state=active --plain --no-legend|awk '{print $1}');do np=$((np+1));cg=$(systemctl show -p ControlGroup --value "$u")
  for q in $(cat "$G$cg/cgroup.procs" 2>/dev/null);do tot=$((tot+1));[ -r "$R/$q/environ" ]||{ [ -d "$R/$q" ]||gn=$((gn+1));continue;}
   d=$(tr '\0' '\n' 2>/dev/null <"$R/$q/environ")||{ [ -d "$R/$q" ]||gn=$((gn+1));continue;};[ -n "$d" ]||[ -d "$R/$q" ]||{ gn=$((gn+1));continue;};rd=$((rd+1));hit=$((hit+$(printf %s "$d"|grep -c "$P")));done;done
 echo "[cred] check: posts $np pids $tot read $rd gone $gn key-hits $hit"
 [ $rd -gt 0 ]||echo "[cred] check: no live agi-post@ process was read, so nothing is proven" >&2
 [ $rd -gt 0 ]&&[ $((tot-gn)) = $rd ]&&[ $hit = 0 ];}
case $1 in check)check;;tick)tick;;"")tick;a=$?;check;b=$?;[ $a -ge $b ]&&exit $a;exit $b;;*)exit 2;;esac
~~~

### agi-cred.service (261 B)
~~~ini
[Unit]
Description=agi-cred: the Console key file for the lane units
[Service]
Type=oneshot
TimeoutStartSec=120
EnvironmentFile=/etc/agi/carry.env
Environment=PATH=/opt/agi/bin:/usr/local/bin:/usr/bin:/bin
Environment=HOME=/root
ExecStart=/opt/agi/bin/agi-cred
~~~

### agi-cred.timer (89 B)
~~~ini
[Timer]
OnBootSec=60
OnUnitActiveSec=300
AccuracySec=1s
[Install]
WantedBy=timers.target
~~~

### agi-land (1855 B)
~~~sh
#!/bin/sh
# agi-land <sender> <post> <sha>: root ff-lands <post>'s <sha> on the trunk, ONE parent edge up: sender = parent(post); a parent with a members cell is an inert group: the land passes to ITS parent; a parent-owner post lands itself; a `lands` cell on the parent narrows which children it takes (absent = all, [] = none).
# each commit in $o..$n signed (root's ring) by the sender or a post under <post> on the parent cells · grow-gate on $o..$n · agi-gate · CAS ff
T=${AGI_TRUNK:-refs/heads/trunk};A=${AGI_RING:?};o=$(git rev-parse -q --verify $T)||exit 1;n=$(git rev-parse -q --verify "$3^{commit}")||exit 1
git merge-base --is-ancestor $o $n||{ echo "refused: not ff";exit 1;};t=$(mktemp -d);trap 'rm -rf $t' EXIT
git show $o:.agi/nodes/.geometry/posts.md|sed -n 's/^  - {/{/p'|jq -r '"\(.name) \(.parent//"")",(select(.members)|"I \(.name)"),(.name as $n|.lands|select(.)|"\($n)>",(.[]|"\($n)>\(.)"))'>$t/p
u(){ x=$1;i=0;while [ "$x" ]&&[ $((i+=1)) -le 32 ];do [ $x = $2 ]&&return;x=$(awk -v n=$x '$1==n{print $2}' $t/p);done;return 1;}
q(){ awk -v n=$1 '$1==n{print $2}' $t/p;};Q=$(q $2);P=$Q;grep -qx "I $Q" $t/p&&P=$(q $Q)
{ [ "$P" != owner ]&&[ "$1" = "$P" ];}||{ [ $1 = $2 ]&&[ "$P" = owner ];}||{ echo "refused: $1 is not the parent of $2";exit 1;}
grep -q "^$Q>" $t/p&&! grep -qx "$Q>$2" $t/p&&{ m=$(sed -n "s/^$Q>\(.\)/\1/p" $t/p|tr '\n' ' ');echo "refused: $Q lands only ${m:-nothing}";exit 1;}
for c in $(git rev-list $o..$n);do s=$(git -c gpg.ssh.allowedSignersFile=$A verify-commit --raw $c 2>&1|sed -n 's/.*signature for \([^@]*\)@agi with.*/\1/p')
[ "$s" ]&&{ [ $s = $1 ]||u $s $2;}||{ echo "refused: $c signed by ${s:-nobody}: not $1, not under $2";exit 1;};done
echo "$o $n $T"|AGI_ALLOWED=$A AGI_TRUNK=$o AGI_NOT=$o grow-gate||exit 1;agi-gate $n||{ echo "refused: engine would not regrow";exit 1;}
git update-ref $T $n $o
~~~

### agi-hook (1224 B)
~~~sh
#!/bin/sh
# agi-hook [SHA]: root. Installs the engine piece `reference-transaction` AS OF a LANDED sha into this repo's .git/hooks (goal:g7.16.1.11.38.1, belam's host act 4c; posts run hooksPath=~/bin, so this guards only config-less runs). SHA must be an ancestor of $AGI_TRUNK and carry the piece. Bytes via sect; written beside the hook and renamed over it (git never runs a half hook), root-owned 0755. No SHA = print the installed sha256, write nothing. The same SHA twice = the same bytes. Any uid: safe.directory=$PWD by env covers git AND sect, so a non-owner reads the repo; a git that still cannot is named, never "not on the trunk"
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=safe.directory GIT_CONFIG_VALUE_0=$PWD
d=$(git rev-parse --git-common-dir)||{ echo "refused: git will not read $PWD (ownership?)";exit 1;};d=$d/hooks;h=$d/reference-transaction
[ "$1" ]||{ sha256sum<$h;exit;}
n=$(git rev-parse -q --verify "$1^{commit}")&&git merge-base --is-ancestor $n ${AGI_TRUNK:?}||{ echo "refused: $1 is not on the trunk";exit 1;}
mkdir -p $d;f=$d/.rt.$$;trap 'rm -f $f' EXIT;sect reference-transaction $n >$f;[ -s $f ]||{ echo "refused: no reference-transaction at $1";exit 1;}
chmod 755 $f&&mv $f $h&&sha256sum<$h
~~~

<!-- THOUGHT:BEGIN — authored, not derived; carried across regenerating scans. The reasoning behind THIS version. -->
SPLIT (DG3 read sets): agi-post@.service moved here whole from engine-post; its ONE loop edit: for e in engine.md engine-[pw]*.md (was engine*.md), so a post reads engine + engine-post + engine-wrap only. G9 + G9.2 + G9.3 (hypothesis:g716111-g9-boot-install-brings-the-boot-set-up; owner 17:5xZ via belam): agi-boot.service + agi-boot run as root once at boot -- the agi-ram ACL pair, a projection of MAIN's checked-out HEAD (the local trunk; no trunk literal in the unit, WorkingDirectory is the one install-time literal) by REUSING the agi-project section, daemon-reload, then ONE start at a time of the boot:true rows that were projected, behind the shared de_live_parents load/io gate cells (fail-CLOSED on a missing or stale reading); every failure is named on stderr, boot CONTINUES, and any failure (ACL, reload, start, gate give-up) makes the unit exit non-zero; a boot row not yet on v5 is skipped by name (belam: by design until its move). G9.4: an unreadable or empty boot-row list is named and fails the unit.
g1.41 A1 (hypothesis:g141-a1-agi-boot-and-its-reprojection-read-only-a-root-pinned-sha; owner 19:0xZ 'Leave it, fix via DG only'; host order: belam refreshes the pin in /etc/agi/carry.env BEFORE the unit swap, the installed pin f024955299 is 457 commits old and the new unit boots NOTHING without a good pin): root's boot chain reads only a 40-hex trunk sha pinned in carry.env, never HEAD. The unit loads EnvironmentFile=/etc/agi/carry.env and its ExecStart extracts this section from $AGI_TRUNK (0 HEAD); agi-boot starts with t=${AGI_TRUNK:?} and a case/length gate (the box-carry shape) BEFORE the first git read, ACL change or start, exit 1 on anything but 40 chars of [0-9a-f]; agi-project already bakes a sha as r (0 HEAD in its ExecStart), so engine.md is untouched. The word HEAD is gone from the boot chain; the pin does not move on a landing (belam's host act, or a later agi-land leaf). Sizes re-measured: agi-boot.service 447 -> 488 B, agi-boot 1477 -> 1532 B. test_agi_boot.py: its fixture exports AGI_TRUNK and one test asserted the old unit.
SM mur on A1 (accept_with_residue, DG1 return 22:35Z): RA1 the pin is gated IN the ExecStart before the first git read (`case $AGI_TRUNK in *[!0-9a-f]*)exit 1;;esac;[ $(echo $AGI_TRUNK|wc -c) = 41 ]||exit 1`, an empty value fails the count; brace-free on purpose, systemd substitutes `${...}` inside an ExecStart word; the inner gate in agi-boot stays as depth). RA3 the fetched script is captured and an empty one fails LOUD (a line on stderr, exit 1) before anything is piped to sh (the old `|sh -s` on a pin whose blob lacks the section ran an empty script and exited 0). RA2 GIT_NO_REPLACE_OBJECTS=1 in the unit's Environment= and exported at the top of agi-boot, so every git read of the pin ignores replace refs (box-carry's shape); the baked agi-project.service text is engine.md's, see the commit report. Sizes re-measured: agi-boot.service 488 -> 688 B, agi-boot 1532 -> 1564 B.
SM mur on A1 c34db81a66 (DEMOTE, SM 23:29Z): RA5 the ExecStart ended `echo "$s"|sh -s`, and /bin/sh is dash, whose echo rewrites a backslash sequence in the fetched script (agi-boot line 8's sed backslash-1 became byte 0x01, so the IO half of the boot gate read an empty PSI and OPENED at any pressure; the bytes differed at byte 860). The ExecStart now defines the fetch as a function f and runs it twice (`[ -n "$(f)" ]` for the loud empty check, then `f|sh -s`): no echo of fetched bytes anywhere, and no percent sign, because the SM-suggested printf format `%s` is a systemd specifier inside a unit (it would need `%%s`, which the lanes that run the line raw under sh would print literally); the second fetch reads the same pinned object, unless a writer of the object store changes or empties it between the two reads (RA8 below). RA6 GIT_NO_LAZY_FETCH=1 beside GIT_NO_REPLACE_OBJECTS=1 on the unit Environment=, the agi-boot export and the baked agi-project printf (a promisor remote plus core.sshCommand in an agi-writable .git/config made a missing pinned object run the sshCommand). What else a group-writable repo config can still steer: measured on git 2.43 in a scratch repo, 15 executable-valued keys (core.fsmonitor, hooksPath, pager, sshCommand, editor, askPass, alternateRefsCommand, diff.external, credential.helper, gpg.program, uploadpack.packObjectsHook, alias.show and pager.show among them) ran for NONE of the git commands root issues on this path (cat-file --batch, show, ls-tree, rev-parse, grep --no-index); include.path IS followed, so an include can set any key, and the objects and refs dirs are writable too. RA8 (SM mur on 5e1c603e39; reproduced in a scratch repo): the pin makes the REF root-held, NOT the BYTES. Git does not re-hash an object on read, so a writer of the objects dir who overwrites a loose object under its own sha path is served by cat-file and show (only git fsck notices) and can forge the script root runs; a racing writer can also empty the second f read, and the unit then exits 0 having booted nothing (same privilege as forging). NOT DONE, banked for belam: a root-owned object store incl. objects/info/alternates, or a hash check of the fetched blob against the pinned tree before sh -s; likewise a root-owned repo config for any key a future command makes git execute. Sizes re-measured below in the headings.
g1.41 A1b (belam rule 03:44Z and 04:4xZ 10-08; DG1's brief b2cefe0f41; alive's agi-vstore, 856 B, sha256 f60191fd12942280569156cc2308e3ab4ec0c82cbb366676d50e77717b2d1fcc, bytes whole from his 04:45Z mail): root reads the pinned trunk ONLY through a store it verified, which closes RA8 for the three root reads of the boot chain. ### agi-vstore fetches the pin over file:// into a root-owned bare store in /run; git index-pack re-hashes every object it receives, so a forged blob, tree or commit (or one served through objects/info/alternates) makes the fetch fail; every later read goes to the store through GIT_DIR. The child upload-pack carries `-c safe.directory=<the gitdir>` (MAIN/.git for a non-bare MAIN, MAIN for a bare one), never `*`, because git's file transport does not hand the env pair to it and MAIN is owned by another uid; the store is built at $V.n and renamed to $V only after BOTH fetches succeed. The piece is installed by the host act at /usr/local/libexec/agi-vstore (root, 0755) and is NEVER read from the trunk it verifies; the host act installs it BEFORE the new agi-boot.service, or the boot fails closed at ExecStartPre. agi-boot.service gains ExecStartPre=/usr/local/libexec/agi-vstore (no - prefix: a failed verification stops ExecStart) and Environment=GIT_DIR=/run/agi-v.git; the baked agi-project.service (engine.md) reads through its OWN store /run/agi-v-project.git (a path-fired re-projection never removes the store agi-boot is reading), takes the pin at run time from carry.env as $AGI_TRUNK (no baked sha, no rev-parse), and agi-project.path watches /etc/agi/carry.env: a re-projection happens when the host act rewrites the pin, never on a trunk move. carry.env gains NO cell. The store keeps a promisor remote to MAIN, so every reader of it keeps GIT_NO_LAZY_FETCH=1. FAIL-CLOSED: a corrupt object in MAIN stops the boot. Still open (goal:g1.41.1): box-carry, agi-land and agi-gate read MAIN's objects. Unrun: systemd itself (ExecStartPre order, PathChanged on carry.env) and root's safe.directory on the real MAIN: the host act's first live proof. The boot lanes boot-cells, boot-pin and boot-execstart take the unit's Environment= words, which carry GIT_DIR=/run/agi-v.git, so each builds a scratch store with the real piece first (DG2's re-cut, landed with the A1b commit). goal:g7.16.1.11.32 (DG1 10-11): agi-boxwake@.service joins this node (INSTALLED by agi-project, STARTED by Wants= in agi-post@.service, STOPPED with the post by PartOf=); the box-wake loop left agi-run because a loop backgrounded from it died with its sleep and nothing restarted it. The unit carries AGI_POST only: the leaf's AGI_[retired]=%i line predates goal:g7.16.1.11.37.
<!-- THOUGHT:END -->
