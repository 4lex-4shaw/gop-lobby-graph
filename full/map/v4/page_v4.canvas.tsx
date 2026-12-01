import { Page, Section, Text, Callout, Metrics, Table, Grid, Bars, ColumnSeries, Rows, Properties, Segmented, Select, Toggle, Input, Button, TableOfContents, BulletList, useGrokTheme, useState, useRef, useEffect, useMemo } from "grok/canvas";
import type { PointerEvent, ReactNode } from "grok/canvas";

const RSA = `
M|John Cornyn|R|S-TX|jd|at|nv|l.88p.jy.y7.au.4q9.3cb.p.i.f0.w.g.ic.0.1.0.7.0.3.2.1
M|J. French Hill|R|H-AR-2|gt|9a|nn|k.8n8.ix.q8.8n.1et.1l8.7.c.bx.k.c.cs.r.1e.c.2.1.11.0.2
M|Ted Cruz|R|S-TX|fx|91|mw|h.7zd.hd.1nt.ap.6my.24d.l.7.if.1c.e.v2.0.1.3.4.0.0.0.3
M|Dan Sullivan|R|S-AK|dm|dr|mh|9.5w2.mt.5xc.8i.83m.u9l.8.7.41.p.d.gq.0.r.1n.4.0.0.0.4
M|Susan M. Collins|R|S-ME|hl|95|mb|c.7kx.q7.2g7.b9.4aw.sxc.p.k.4j.k.c.7o.0.3.2.3.1.2.0.5
M|Andy Barr|R|H-KY-6|g3|d7|ma|v.6gm.mh.sm.94.cbh.6f2.4.2.5j.r.9.9g.t.3.0.3.2.f.1.6
M|Ken Calvert|R|H-CA-41|dz|83|lw|6.c2v.qe.8l.ch.j1.6hn.5.4.v5.m.7.pp.d.0.0.1.3.i.0.7
M|Robert J. Wittman|R|H-VA-1|j5|d5|lv|1f.4sw.g0.gz.7a.wv.8pq.7.4.3n.u.6.gc.h.1a.r.3.4.16.0.8
M|Brian K. Fitzpatrick|R|H-PA-1|9s|c6|lu|1r.3ci.p7.lj.60.1e0.7bz.6.7.6l.e.b.ay.e.0.0.2.4.w.2.9
M|Tom Cole|R|H-OK-4|ib|9d|ls|a.alp.xv.0.ar.ds.0.8.2.193.o.6.1ah.e.6.0.1.2.m.0.a
M|Jacky Rosen|D|S-NV|a2|a2|lg|n.6vr.ko.1zx.bx.72b.kh2.7.1.6d.p.e.vz.0.0.0.4.3.2.1.b
M|Roger F. Wicker|R|S-MS|lb|ae|l1|p.80v.ns.1z.b1.b7.m.j.k.x4.v.g.kb.0.0.0.6.0.1.0.c
M|Tammy Baldwin|D|S-WI|4w|dz|ky|1h.501.i5.68.a7.5ox.lhp.9.7.km.a.8.ew.0.0.0.3.2.0.0.d
M|Deb Fischer|R|S-NE|ly|57|kx|15.52t.m3.jr.8g.ld.5vs.e.a.61.g.a.d0.0.1.0.8.0.5.0.e
M|John R. Curtis|R|S-UT|kn|8c|kw|18.5fl.m2.p.8x.1v1.27.3.1.8g.p.c.42.o.1h.2k.4.4.k.0.f
M|Shelley Moore Capito|R|S-WV|lj|8e|ku|1q.3yc.ox.1j.8c.hz.0.d.5.mq.d.6.9v.0.1d.3u.4.1.4.0.g
M|Bill Hagerty|R|S-TN|co|6m|kr|r.6pv.mj.13h.7x.1be.0.4.3.7q.x.f.2i.0.1.0.5.0.4.2.h
M|Bill Cassidy|R|S-LA|8d|bn|kh|t.6l9.jt.wp.a8.a.f3.m.e.h0.i.9.a6.0.0.0.4.0.5.0.i
M|John Barrasso|R|S-WY|iu|8s|kh|j.8pi.qc.l5.9y.ra.0.7.e.9p.j.b.lw.0.0.0.3.0.1.0.j
M|Marsha Blackburn|R|S-TN|lr|bm|kg|12.5qz.jv.89.8r.av.0.g.4.bf.g.8.7b.0.1.0.5.0.0.1.k
M|Jim Banks|R|S-IN|f0|c9|kf|11.6ac.im.94.8m.34a.0.5.8.5h.j.8.fn.5.3.4.4.1.4.0.l
M|Jason Smith|R|H-MO-8|hs|aj|kc|1.f4q.176.0.ck.47.0.6.5.k4.j.0.os.17.0.0.2.2.q.0.m
M|Tim Scott|R|S-SC|ho|5d|kc|21.3y1.54.6q.5z.2s.0.h.9.ds.r.0.6m.0.b.0.4.1.0.1.n
M|Mark R. Warner|D|S-VA|8o|9d|k8|5.9xi.po.2p2.ey.57.0.e.7.85.s.c.1cw.0.1.1.5.0.8.0.o
M|David G. Valadao|R|H-CA-22|a5|by|k0|20.3ld.ln.42.60.2yb.fzt.6.6.4n.b.2.9a.13.0.0.3.3.8.0.p
M|Christopher A. Coons|D|S-DE|gp|b9|jw|1b.4rk.mq.n1.7t.6r.0.7.a.dn.17.q.ok.0.1.0.5.1.b.0.q
M|Roger Marshall|R|S-KS|ix|ev|ju|1s.3so.kq.9j.5u.25c.10j9.6.6.fe.8.6.1o.0.0.0.4.0.1.0.r
M|Ruben Gallego|D|S-AZ|8i|d3|js|s.739.e3.lv.e1.j8z.fmf.3.6.4h.h.9.nu.4.0.0.5.3.0.0.s
M|Kevin Hern|R|H-OK-1|j6|8v|js|1a.5cq.mm.2h.6y.21d.0.2.4.50.c.4.cr.13.2g.6s.1.3.j.0.t
M|Earl L. "Buddy" Carter|R|H-GA-1|bw|a6|jm|2m.30u.jo.2x.5x.0.dl.5.9.cn.e.0.5t.w.2.0.2.5.k.0.u
M|Steve Scalise|R|H-LA-1|h6|ag|jl|3.drv.lw.6s.7f.0.0.f.f.9o.f.9.1af.31.0.0.0.2.1a.0.v
M|Michael Lawler|R|H-NY-17|ft|ci|jk|2j.2ux.k1.b2.5w.4l1.9sg.0.2.ak.v.a.d0.t.0.0.2.3.p.1.w
M|Tom Cotton|R|S-AR|hv|ea|jg|1v.3dl.d3.tn.5k.gf.0.9.3.a1.q.c.gu.0.0.0.4.1.0.0.x
M|Edward J. Markey|D|S-MA|8l|b7|j9|2l.2dl.5w.14i.4o.17.2m7.7.6.dp.d.8.4g.0.0.0.4.0.0.0.y
M|Mariannette Miller-Meeks|R|H-IA-1|k7|et|j3|2a.30t.wl.3z.5v.2d7.9d0.2.4.jc.4.4.7u.18.0.0.2.3.16.1.z
M|Thom Tillis|R|S-NC|ii|9i|j2|m.8ue.it.5b.9z.y.0.c.c.ay.p.8.cs.0.0.0.5.0.7.0.10
M|Tim Kaine|D|S-VA|9z|7f|iz|i.7af.j1.293.ck.1f.0.4.f.9b.v.r.1e5.0.0.0.4.0.2.0.11
M|Martin Heinrich|D|S-NM|ch|aa|iw|d.a3g.nt.0.db.g.4j.6.8.df.b.7.100.0.1.0.4.0.1.0.12
M|Brett Guthrie|R|H-KY-2|i1|ch|iw|4.clm.1i7.g7.e6.28.0.5.5.97.b.6.kk.23.0.0.1.3.15.0.13
M|Steve Womack|R|H-AR-3|jj|b5|iw|24.3vm.e0.1.6i.4g.4.9.7.l5.e.8.ay.7.0.0.1.2.n.0.14
M|Bill Huizenga|R|H-MI-4|d1|gt|iw|4m.21w.gf.17.3o.1vx.8xc.3.8.5d.l.a.3y.j.0.0.2.2.1q.0.15
M|Steven Horsford|D|H-NV-4|69|dn|iu|1p.41v.mi.17.8q.3hp.2g.9.2.24.c.a.kv.k.0.0.1.5.6.0.16
M|Tom Emmer|R|H-MN-6|kp|bk|iu|8.az1.xb.lf.9h.7j.0.6.7.1k.k.9.k8.2j.0.0.1.4.1c.1.17
M|Richard Hudson|R|H-NC-9|79|eu|it|16.5d6.tx.8.74.1.a6.3.9.6u.c.5.c8.m.0.0.1.1.a.0.18
M|Todd Young|R|S-IN|ei|d9|is|29.3g9.bg.eg.5x.4i.0.f.3.86.v.f.8e.0.0.0.4.0.0.0.19
M|Bryan Steil|R|H-WI-1|7p|7w|is|2u.2th.ko.52.56.3rh.4q2.1.4.58.f.6.3e.w.2.0.4.4.1.0.1a
M|David McCormick|R|S-PA|fy|e6|iq|17.4w4.h5.sa.7z.bwe.1o72.4.0.3r.d.9.5m.0.2.2.5.0.4.0.1b
M|Juan Ciscomani|R|H-AZ-6|fn|e7|ip|3z.23f.jp.73.4c.4y3.cp6.2.3.gu.a.2.7j.p.0.0.2.5.0.1.1c
M|Haley M. Stevens|D|H-MI-11|6y|4w|io|1u.46c.c3.24.9n.q69.uc.2.5.3r.f.7.ac.b.0.0.3.2.6.0.1d
M|Young Kim|R|H-CA-40|e2|bt|io|2o.30e.hu.4x.4x.3e7.5op.2.0.4y.11.9.ei.w.0.0.3.3.i.0.1e
M|Jimmy Panetta|D|H-CA-19|dn|82|in|3c.2l0.hu.0.62.l7.0.3.6.5q.l.e.6g.y.1.0.2.5.o.0.1f
M|Mike Johnson|R|H-LA-4|g7|as|in|2.chl.xf.1zk.82.0.kv.7.8.19.i.0.wb.3q.0.0.0.3.1.0.1g
M|Adrian Smith|R|H-NE-3|jq|cj|im|2k.394.gq.0.54.8a.0.6.4.97.i.0.87.o.0.0.2.2.1k.0.1h
M|Mike Rounds|R|S-SD|hk|fs|il|30.2w1.h2.w.4t.mp.wz.7.6.4q.t.e.2n.0.0.0.6.0.1.0.1i
M|John R. Carter|R|H-TX-31|ml|f1|ii|31.2xx.7a.7x.3x.2b.0.b.6.ke.j.0.6w.4.0.0.1.3.1.1.1j
M|Jerry Moran|R|S-KS|hf|dr|ie|2w.39s.8b.c.4s.0.0.9.b.hj.i.8.2g.0.b.k.6.0.6.1.1k
M|Elissa Slotkin|D|S-MI|8t|87|ib|1m.4j1.4l.bz.9z.j21.gpk.2.4.2o.o.c.dt.1.1.0.4.2.0.0.1l
M|Frank Pallone, Jr.|D|H-NJ-6|9v|9x|i9|b.a4m.vz.0.9j.0.0.9.2.4n.b.5.br.1s.7.0.1.3.r.0.1m
M|August Pfluger|R|H-TX-11|oh|a9|i8|23.39m.c2.o3.5m.47.0.2.2.6i.k.7.6m.1e.3.3.2.2.8.1.1n
M|John Thune|R|S-SD|io|c2|i8|g.9qm.bs.5p.9t.0.0.f.b.7p.p.c.eh.0.0.0.4.0.2.0.1o
M|John Boozman|R|S-AR|f4|6d|i7|2f.3gv.6i.7v.4o.0.0.h.7.8l.g.e.73.0.1n.4e.6.0.5.0.1p
M|Rick Scott|R|S-FL|d0|42|i6|3j.1ti.9j.wg.37.13c.fg.4.2.7s.z.0.em.0.0.0.5.0.0.1.1q
M|Doris O. Matsui|D|H-CA-7|9b|dk|i3|2q.33t.hp.b.4v.3o.gm.8.9.4x.8.3.98.10.0.0.1.3.0.0.1r
M|Blake D. Moore|R|H-UT-1|gm|ab|i3|2p.36f.fd.6.51.ec.dj.2.2.5n.f.0.6o.y.a.p.2.3.6.0.1s
M|Josh Gottheimer|D|H-NJ-5|cp|b1|hx|5d.1rv.dl.p.3m.kz.0.b.7.5g.b.6.8s.4.3m.m4.2.6.0.0.1t
M|Jodey C. Arrington|R|H-TX-19|hi|bk|hw|2t.31n.ck.70.5e.g.0.7.a.251.b.6.52.l.0.0.3.2.7.0.1u
M|Terri A. Sewell|D|H-AL-7|3m|cf|hw|3p.2a9.mf.0.5k.5y.0.5.5.5g.c.b.6a.u.3.0.3.3.1o.0.1v
M|David P. Joyce|R|H-OH-14|j9|6c|hv|2y.2yq.gv.1.5n.26.0.1.8.jm.f.0.7u.j.h.2.2.5.z.0.1w
M|Chris Pappas|D|H-NH-1|9t|dc|ht|22.3uj.ac.4y.7z.2aw.fgk.3.1.34.c.6.eq.c.1.0.2.0.0.0.1x
M|Gus M. Bilirakis|R|H-FL-12|qc|4m|hs|43.2b8.fu.9.4g.kj.0.5.6.bn.f.6.6u.8.0.0.2.4.7.0.1y
M|Gary C. Peters|D|S-MI|i5|6t|hp|36.2z2.6j.17.52.0.0.e.7.ap.l.9.h8.0.f.d.4.0.b.0.1z
M|Robert E. Latta|R|H-OH-5|lh|fv|hp|40.2b9.hl.6.4q.1r.0.b.6.4s.d.5.3r.x.4.0.1.2.1a.0.20
M|Dan Newhouse|R|H-WA-4|l0|64|ho|3q.2kr.b5.a.4j.fu.5d.3.7.3i.b.2.3w.10.15.2l.3.4.j.0.21
M|Julia Letlow|R|H-LA-5|hb|4s|hn|1e.55w.fs.b6.7s.aqi.jj.1.2.1o.a.4.b6.y.o.15.2.3.g.0.22
M|Maria Cantwell|D|S-WA|b4|8v|hm|o.8v3.n.8d.dn.4.0.c.c.id.9.6.xw.0.0.0.6.0.8.0.23
M|Pete Ricketts|R|S-NE|ku|c4|hk|25.3e4.k7.ac.60.13h.ifh.1.0.3c.m.i.d8.0.a.a.4.0.7.0.24
M|Mike Thompson|D|H-CA-4|jt|e4|hk|2r.33m.hv.9.5c.26s.38e.7.3.4d.8.0.5m.3.0.0.1.2.0.1.25
M|Ben Ray Luján|D|S-NM|aw|al|hj|10.5s5.gb.wf.90.7m.0.7.4.6i.a.5.fa.0.0.0.6.1.0.0.26
M|Jack Reed|D|S-RI|gz|5u|hh|28.3vy.bx.1.58.0.0.9.9.s0.m.a.5i.0.0.0.4.0.c.0.27
M|Raja Krishnamoorthi|D|H-IL-8|83|f3|hh|3l.2rd.7f.0.4l.bg.1jt.8.2.2x.a.7.47.k.1.0.3.2.1.0.28
M|Don Bacon|R|H-NE-2|jy|co|hf|6u.1a7.c1.1i.3g.26k.5lm.1.6.38.p.9.4b.1e.0.0.2.5.16.2.29
M|David Schweikert|R|H-AZ-1|im|g1|hf|48.2ak.ck.1i.56.lj.8by.6.8.46.8.2.7d.c.0.0.2.6.0.0.2a
M|Darin LaHood|R|H-IL-16|h3|9n|he|u.5sr.s5.1eo.73.f.0.1.3.68.l.8.gd.n.8.0.3.1.n.0.2b
M|Mario Diaz-Balart|R|H-FL-26|ey|51|he|1j.50b.gs.0.5v.0.0.6.2.74.j.c.f9.l.1.0.1.5.d.0.2c
M|Cindy Hyde-Smith|R|S-MS|dy|gv|hd|2x.2wi.c5.8r.4y.ld.4tw.4.4.ar.7.5.69.0.0.0.5.0.1.0.2d
M|Ron Wyden|D|S-OR|g2|6c|hc|2s.3es.6k.d.5a.0.0.i.a.bn.a.a.al.0.8.9.5.0.8.0.2e
M|Adam B. Schiff|D|S-CA|59|bq|hc|2b.3vt.3n.y.85.5c.0.2.9.61.c.9.n7.b.1.1.4.1.1.0.2f
M|Sam Graves|R|H-MO-6|ji|63|ha|2n.36j.gx.0.6j.0.0.6.8.ss.g.0.58.j.0.0.2.1.j.0.2g
M|Hakeem S. Jeffries|D|H-NY-8|94|a6|h9|f.8ms.tl.w9.ad.6.es.4.7.3.i.h.2bu.1h.1.0.0.5.k.0.2h
M|Joni Ernst|R|S-IA|jm|d0|h9|4c.26l.9v.6t.4q.a.f.l.h.6n.o.b.20.0.0.0.4.0.6.1.2i
M|Michael R. Turner|R|H-OH-10|h7|d2|h3|6q.1g7.6q.1v.23.ig.4ju.9.3.29.p.a.w.m.0.0.2.3.17.0.2j
M|Thomas H. Kean, Jr.|R|H-NJ-7|lj|cq|h2|4n.1zz.cy.55.3v.fq.3qu.0.1.3m.m.6.9p.q.12.1d.2.2.1b.1.2k
M|John Joyce|R|H-PA-13|fi|ex|h2|27.3lt.l7.x.5f.6y.0.5.1.bv.a.0.2u.i.0.0.1.0.1t.0.2l
M|Mike Crapo|R|S-ID|lo|8k|h0|1i.439.am.15w.4m.0.0.g.b.56.d.6.4b.0.0.0.4.0.7.1.2m
M|Tim Sheehy|R|S-MT|ff|ek|gx|14.5rr.bh.7v.8t.d7b.1dr3.0.1.3r.d.3.he.0.3.0.3.0.0.0.2n
M|Andrew R. Garbarino|R|H-NY-2|fb|7j|gw|1z.366.lf.n9.6p.99.g.4.2.4i.6.5.92.1r.2.1.3.3.z.0.2o
M|Robert B. Aderholt|R|H-AL-4|kl|5w|gu|5n.1ta.7f.21.2u.0.0.8.3.j4.f.9.48.j.i.0.1.1.b.0.2p
M|David Rouzer|R|H-NC-7|io|6h|gt|2e.3h2.et.1.4w.47.3.4.5.2y.f.4.79.c.6.2.3.3.6.0.2q
M|Beth Van Duyne|R|H-TX-24|mc|60|gr|3b.2ld.e8.3m.4m.16.21.1.3.5o.d.6.46.o.1.0.2.3.n.3.2r
M|Charles J. "Chuck" Fleischmann|R|H-TN-3|mi|dj|gp|2c.3no.ao.0.5t.0.0.7.2.f4.h.3.a0.b.0.0.2.4.c.0.2s
M|Gregory F. Murphy|R|H-NC-3|7c|4m|go|4r.23q.c4.c.46.pk.9d.5.0.9p.c.4.2k.e.0.0.4.2.j.0.2t
M|James E. Risch|R|S-ID|oa|aq|go|4j.26g.dk.2.40.9.25.7.7.3w.13.k.fb.0.1.0.6.0.0.1.2u
M|Thomas R. Suozzi|D|H-NY-3|9e|be|gn|44.2ff.bn.1.72.3nk.67k.1.7.1h.f.6.81.9.e.2.2.2.1e.0.2v
M|Virginia Foxx|R|H-NC-5|jf|5g|gi|6l.1fk.9s.0.3g.0.9g.6.7.6p.8.4.av.w.8.d.3.2.3.0.2w
M|Ritchie Torres|D|H-NY-15|7z|7a|gg|5g.1rp.6v.6w.34.379.0.2.5.3n.e.0.2w.e.d.i.2.6.7.0.2x
M|Angie Craig|D|H-MN-2|cd|bm|gf|1t.43y.hr.9.9u.8qr.1sb.1.4.1q.8.4.b0.e.0.0.1.2.0.1.2y
M|Bradley Scott Schneider|D|H-IL-10|2q|75|gd|4y.1uj.ib.0.4o.b.r.3.6.6n.p.8.4s.10.1.0.2.3.0.0.2z
M|Brian Schatz|D|S-HI|6i|9v|gc|4e.2f7.7p.0.43.0.0.a.6.iy.o.i.db.0.0.0.5.1.0.0.30
M|Carol D. Miller|R|H-WV-1|ds|7d|gb|2v.32f.g3.0.67.c.1.3.6.5d.c.0.2n.g.y.c.1.1.k.0.31
M|Lisa Blunt Rochester|D|S-DE|90|9b|gb|z.6un.ko.2a.b9.e.0.4.7.4q.c.5.te.7.0.0.4.3.0.0.32
M|John W. Hickenlooper|D|S-CO|93|an|gb|1x.3sj.9x.ec.5o.e8.0.1.2.6q.a.6.go.0.a.g.4.0.0.0.33
M|Ann Wagner|R|H-MO-2|r7|29|gb|58.1rl.eo.1o.38.15.4b.6.3.4g.p.4.4e.8.0.0.2.2.1g.1.34
M|Joseph D. Morelle|D|H-NY-25|6s|5y|g8|3k.27d.a6.hb.59.re.0.2.3.1q.e.5.7d.g.1.0.4.3.2.2.35
M|Bernie Moreno|R|S-OH|fr|d8|g8|1w.3oh.7w.nt.6r.19ck.1txq.0.2.2u.c.3.a1.0.0.0.5.0.4.1.36
M|Ted Budd|R|S-NC|m6|cm|g8|26.3tm.6a.81.68.0.0.7.6.62.i.g.51.0.0.0.5.2.6.0.37
M|Mike Lee|R|S-UT|fq|7l|g7|5p.1y9.3g.0.3q.2s.0.6.e.bn.i.b.8z.0.0.0.4.0.1.0.38
M|Jeanne Shaheen|D|S-NH|lg|77|g6|50.294.3n.0.4x.0.0.b.8.gw.r.q.al.0.0.0.6.1.6.0.39
M|Susie Lee|D|H-NV-3|5u|ge|g4|5w.1q4.9k.1.58.1jl.af.3.5.4t.a.0.2m.f.a.b.2.3.5.0.3a
M|Mike Carey|R|H-OH-15|dd|e9|g4|19.4yh.ni.g5.8f.1dr.31y.0.3.4n.6.3.d9.e.0.0.4.1.7.0.3b
M|Scott H. Peters|D|H-CA-50|dj|3x|g3|41.27e.k2.1j.4n.2n.0.6.6.5o.9.1.50.g.3.2.2.4.n.0.3c
M|Steve Daines|R|S-MT|m1|6l|g3|1k.51y.dc.4.6f.0.0.3.4.9i.k.g.b0.0.1.0.4.0.0.0.3d
M|Lisa Murkowski|R|S-AK|5a|f5|g1|4p.2bb.51.2.50.d.0.j.c.ei.d.4.6q.0.0.0.4.1.1.0.3e
M|Robert Menendez|D|H-NJ-8|f3|bv|g1|1y.46t.87.0.90.1cn.cq.5.4.17.b.6.5k.6.1.0.1.3.l.0.3f
M|Maria Elvira Salazar|R|H-FL-27|c1|4v|fz|8n.ym.6t.2a.1x.3z.1tm.1.5.5f.j.g.9j.x.b.j.2.3.7.0.3g
M|Patty Murray|D|S-WA|8x|4o|fz|3u.2ov.6l.j.4x.0.0.k.i.cj.b.9.ai.0.0.0.4.0.2.0.3h
M|Zoe Lofgren|D|H-CA-18|70|8d|fz|6k.1jt.5t.g.2q.8j.0.7.3.31.a.4.1q.14.1n.1r.2.3.0.0.3i
M|Lisa C. McClain|R|H-MI-9|hq|bx|fz|4s.21b.cx.1q.3t.48.0.2.1.3w.j.9.4e.19.1c.46.2.2.4.0.3j
M|Kathy Castor|D|H-FL-14|9l|fj|fx|4z.21g.b9.2.4a.35y.abf.2.8.37.9.5.3s.6.0.0.2.1.e.0.3k
M|Linda T. Sánchez|D|H-CA-38|aw|ca|fw|34.2yu.a2.0.3i.8c.0.7.5.22.a.6.1y.h.0.0.1.5.j.0.3l
M|Kirsten E. Gillibrand|D|S-NY|6e|5x|fw|4q.1t8.64.gw.2m.t.0.f.e.72.b.b.8m.0.0.0.4.1.2.0.3m
M|H. Morgan Griffith|R|H-VA-9|mo|h2|fw|2z.2zy.ea.0.4p.3.4.6.4.5w.8.3.3k.m.0.0.4.1.2.1.3n
M|Ashley Hinson|R|H-IA-2|ky|e1|ft|13.5ie.gg.hj.84.92.t.3.1.3w.8.4.f7.d.0.0.3.1.0.0.3o
M|Mike Rogers|R|H-AL-3|j1|5b|fs|q.89f.dc.0.ba.0.0.0.3.16t.r.0.ja.7.0.0.1.2.g.0.3p
M|Zachary Nunn|R|H-IA-3|ex|dh|fp|3v.27o.hi.66.4a.2ib.83w.2.1.5k.0.c.0.g.0.0.3.1.0.0.3q
M|Mike Bost|R|H-IL-12|c1|3r|fo|5o.1m5.g8.1.3o.32.k.2.4.4m.b.2.3c.p.3.0.3.4.1p.3.3r
M|Mark Kelly|D|S-AZ|9x|ao|fo|32.38t.o.1g.3j.1r.0.3.3.74.p.a.eq.0.0.0.5.0.1.0.3s
M|Elise M. Stefanik|R|H-NY-21|j4|4p|fn|5z.1ig.82.85.2s.0.0.5.4.6t.o.9.1j.1b.0.0.3.4.a.1.3t
M|Pete Aguilar|D|H-CA-33|bo|9q|fm|x.69h.wr.ed.bg.e8.0.3.3.e.g.6.wu.y.0.0.1.4.0.0.3u
M|Gregory W. Meeks|D|H-NY-5|89|8d|fl|4o.1se.dg.an.37.1a.0.5.9.1v.19.q.lz.y.0.0.2.6.1w.0.3v
M|Christopher Murphy|D|S-CT|hy|g5|fl|5a.274.-2.m.51.0.0.8.a.7l.t.h.aw.0.1.0.3.0.2.0.3w
M|Laurel M. Lee|R|H-FL-15|hw|69|fl|38.2jr.b5.9w.5q.6z.0.1.4.3o.6.0.by.u.f.0.3.2.1.1.3x
M|Eric Schmitt|R|S-MO|lx|cy|fj|1d.5gl.5v.bp.7f.32.0.5.0.3p.d.9.ca.0.0.0.4.0.3.0.3y
M|Sheldon Whitehouse|D|S-RI|i9|c9|fh|4v.1w8.5e.cn.45.0.5.9.8.76.7.6.61.0.z.2o.6.0.1.0.3z
M|Brian J. Mast|R|H-FL-21|i7|4t|fh|8i.13y.4u.k.2j.ee.2d.6.2.3v.18.g.7g.o.1.2.2.4.l.0.40
M|Claudia Tenney|R|H-NY-24|fu|fy|fh|2d.3i4.ef.15.5h.0.0.3.4.6n.d.7.7s.j.0.0.3.1.19.0.41
M|Bruce Westerman|R|H-AR-4|k8|75|fg|3x.28e.is.3h.5k.0.0.5.4.cq.4.4.9u.1d.8.h.2.4.s.0.42
M|Mitch McConnell|R|S-KY|6z|7c|fg|60.1w6.28.0.2z.0.0.v.j.fg.d.c.7j.0.1.f.5.0.6.0.43
M|Cynthia M. Lummis|R|S-WY|nf|du|fe|45.2dd.6o.6m.43.3l.0.7.4.6e.9.2.5u.0.0.0.3.1.0.1.44
M|Margaret Wood Hassan|D|S-NH|bt|da|fd|1l.4qu.b7.0.77.1a.0.4.2.a4.7.7.cy.0.0.0.5.0.b.0.45
M|Andy Kim|D|S-NJ|4q|b6|fd|3a.2zx.2i.s.5w.5o.91.1.6.2r.s.5.ek.2.0.0.5.2.0.0.46
M|Rosa L. DeLauro|D|H-CT-3|ca|3y|fd|3n.2oi.7u.l.5e.0.0.9.4.3w.d.4.9q.f.1.0.1.2.i.0.47
M|Debbie Wasserman Schultz|D|H-FL-25|4p|bp|fc|4k.2c2.7u.0.42.8i.2v.8.6.2o.6.4.eo.9.0.0.2.1.1.1.48
M|John James|R|H-MI-10|md|6s|fa|9z.kp.80.62.2d.ks.5i1.0.4.6p.j.i.hy.f.n.16.1.2.7.0.49
M|Harold Rogers|R|H-KY-5|jn|3v|fa|4h.2f2.65.0.3w.0.0.7.5.gd.h.0.74.4.0.0.1.0.7.0.4a
M|Henry Cuellar|D|H-TX-28|eq|fr|fa|42.2hc.aj.3.3w.7d.5l.8.7.d.b.8.9c.3.0.0.1.2.q.b.4b
M|Jeff Merkley|D|S-OR|7n|8z|f9|67.1rg.57.1.2p.0.0.a.7.l9.l.c.i.0.0.0.6.0.2.0.4c
M|Darrell Issa|R|H-CA-48|o0|e3|f8|4t.283.79.5.39.4.0.6.1.75.r.e.92.8.0.0.3.4.o.0.4d
M|Michael K. Simpson|R|H-ID-2|mg|b8|f7|2h.3ik.9s.3.62.0.0.1.3.gg.d.2.6q.a.5.5.1.3.0.0.4e
M|Diana DeGette|D|H-CO-1|hh|6w|f6|5e.1tm.c5.0.3z.199.5x.6.e.1x.8.4.2e.a.0.0.1.2.l.0.4f
M|David Kustoff|R|H-TN-8|jw|2s|f4|56.1wd.c1.0.3q.0.0.4.3.42.d.5.8r.7.c.0.1.1.16.3.4g
M|Suzan K. DelBene|D|H-WA-1|7x|66|f3|35.2m5.j8.2j.5b.36.0.4.5.26.9.7.5c.p.1.4.1.4.0.0.4h
M|Katherine M. Clark|D|H-MA-5|ao|9m|f2|7.94o.sz.2wp.be.0.0.5.5.f.8.c.1f9.k.d.1.0.2.c.0.4i
M|Jay Obernolte|R|H-CA-23|o7|bx|f1|3m.2h3.fy.0.5h.b4.j.1.1.53.d.3.41.l.0.0.3.4.g.0.4j
M|Richard E. Neal|D|H-MA-1|dq|94|f1|y.623.nj.uw.6q.1p.0.5.4.y.8.e.ki.j.0.0.2.2.0.0.4k
M|Max L. Miller|R|H-OH-7|gq|fm|ez|3g.2d1.8t.ex.51.n1.7zj.1.0.2p.a.0.f6.7.1.0.2.2.f.1.4l
M|Robin L. Kelly|D|H-IL-2|26|3w|ey|6v.1dm.a0.0.3o.zk.0.6.5.2z.a.0.c6.z.0.0.1.3.c.0.4m
M|Jennifer A. Kiggans|R|H-VA-2|f2|eh|ey|3o.2d7.g3.3i.4f.1qz.8rq.0.0.3l.1.j.6w.t.0.0.3.1.3.0.4n
M|Guy Reschenthaler|R|H-PA-14|oa|7q|ex|1n.48k.i2.31.5e.9r.0.2.1.15.k.5.19.m.0.0.1.1.1j.0.4o
M|Tammy Duckworth|D|S-IL|5i|71|ew|73.127.49.fj.20.1e.0.8.3.8y.q.j.32.0.0.0.4.1.0.0.4p
M|Yvette D. Clarke|D|H-NY-9|ef|gl|eu|6j.1gv.9a.0.3s.82.0.5.3.3y.f.6.dk.h.0.0.1.4.6.0.4q
M|Katie Boyd Britt|R|S-AL|n6|bg|er|w.7f1.9x.2.ay.0.0.2.0.3x.h.9.g4.0.a.k.5.0.b.0.4r
M|Andy Harris|R|H-MD-1|f6|fs|eq|90.z5.5s.0.25.f.1o.4.6.cp.f.3.8a.y.2.0.1.0.9.0.4s
M|Ryan K. Zinke|R|H-MT-1|no|8t|ep|59.22b.3i.23.4d.4f.38a.3.4.1h.j.5.5h.8.0.0.2.2.0.0.4t
M|Jimmy Gomez|D|H-CA-34|8q|4z|el|6e.1my.5d.0.3n.20n.nn.3.6.2d.a.7.8s.8.1.0.2.5.9.0.4u
M|Jon Husted|R|S-OH|eh|eg|ej|1c.4jw.ok.qt.96.1gaq.2s2w.0.0.3y.2.1.cn.0.0.0.5.0.4.0.4v
M|Nancy Mace|R|H-SC-1|75|cw|ej|ba.km.2x.22.1p.rh.2re.6.4.5a.j.d.42.4.0.0.3.3.h.1.4w
M|Jack Bergman|R|H-MI-1|qn|eo|ed|3h.21k.93.ps.3e.6h.a3.2.1.2f.h.6.54.4.0.0.3.4.0.0.4x
M|James Lankford|R|S-OK|mj|9m|ec|5m.1x2.5z.2.3l.0.0.7.7.7e.e.a.76.0.0.0.4.0.0.0.4y
M|Chrissy Houlahan|D|H-PA-6|2l|6q|ec|7b.1a1.8w.b.3n.64.0.1.5.2l.b.d.7t.s.1.0.2.2.s.2.4z
M|Vern Buchanan|R|H-FL-16|hn|f7|eb|6a.1kl.8w.9.2v.0.0.9.6.6y.e.6.8u.8.0.0.2.1.v.0.50
M|Nicole Malliotakis|R|H-NY-11|au|5d|eb|5r.1oc.b9.1n.3p.0.0.3.5.4n.d.5.3m.n.b.0.2.5.k.0.51
M|Frank D. Lucas|R|H-OK-3|h4|i9|eb|7v.14j.9t.0.2f.45.0.5.8.68.a.3.5p.r.0.0.2.3.0.0.52
M|Amy Klobuchar|D|S-MN|dt|7r|e8|a5.tc.4f.5.1n.1h.0.f.c.f9.8.a.2v.0.0.0.6.0.8.2.53
M|Angela D. Alsobrooks|D|S-MD|8p|9z|e7|e.7sn.9a.2k4.ft.2p9.3z7.1.0.1a.5.3.13p.0.0.0.4.1.0.1.54
M|Donald G. Davis|D|H-NC-1|7w|d4|e7|4u.1yp.g2.0.6g.773.6sv.0.1.28.i.0.3y.a.0.0.2.1.0.0.55
M|John Kennedy|R|S-LA|mk|aj|e6|62.1vj.2o.0.3d.0.0.a.6.bh.a.6.5v.0.1.0.4.0.5.0.56
M|Adam Smith|D|H-WA-9|9n|6g|e5|4b.2ck.ba.0.47.1.0.8.4.13.q.0.bc.7.e.2.1.4.m.0.57
M|Jon Ossoff|D|S-GA|5g|gq|e5|ac.od.69.1t.2r.396.3gm.7.4.3s.f.a.z.0.0.0.3.0.5.0.58
M|Alex Padilla|D|S-CA|3x|8p|e4|3r.2p6.3s.36.4m.0.0.4.6.9c.8.9.8w.0.0.0.7.2.0.0.59
M|Ashley Moody|R|S-FL|m9|eb|e2|1g.4ol.iq.hm.80.ph.6af.0.0.2e.4.2.xt.0.3.5.6.0.0.0.5a
M|Ronny Jackson|R|H-TX-13|n3|eg|e1|3i.21k.38.vj.2t.2.0.3.3.1t.q.0.5c.c.7.0.4.1.p.0.5b
M|Kevin Cramer|R|S-ND|ny|6d|e1|5x.1k4.ci.2i.3x.1.0.4.3.50.e.d.64.0.0.0.4.0.0.3.5c
M|Darren Soto|D|H-FL-9|3d|bd|e0|65.1h1.g0.1.3s.g8.je.3.6.1l.c.7.9a.e.0.0.2.4.0.0.5d
M|Lloyd Smucker|R|H-PA-11|7q|fd|e0|54.1ww.ch.0.30.0.0.5.3.70.6.8.26.n.1.0.3.3.i.0.5e
M|Richard J. Durbin|D|S-IL|72|92|dz|8z.ps.1q.di.1b.0.0.g.c.fy.n.g.5z.0.0.0.3.0.2.0.5f
M|Tim Walberg|R|H-MI-5|fl|46|dz|70.1bo.ah.0.2w.2.0.5.5.8l.c.1.4q.s.1.1.2.3.s.0.5g
M|Rick Larsen|D|H-WA-2|dd|6n|dz|3t.2dq.ib.0.5a.1.0.5.1.1m.b.4.9p.w.13.14.1.3.n.0.5h
M|Mike Kelly|R|H-PA-16|ea|6g|dz|5h.1uy.a6.0.3v.0.0.3.4.9y.d.0.55.7.8.5.1.2.1h.0.5i
M|Catherine Cortez Masto|D|S-NV|b8|b4|dx|33.322.3m.4h.2y.r.0.3.2.a9.6.5.6k.0.1.0.4.2.8.0.5j
M|Joe Neguse|D|H-CO-2|6p|el|dv|4w.241.94.0.46.0.0.3.5.7u.c.4.6w.d.0.0.3.4.0.0.5k
M|Lori Trahan|D|H-MA-3|4g|dy|dv|39.2vw.8d.0.5h.0.0.4.2.3s.d.5.32.d.0.0.1.5.1b.0.5l
M|Marcy Kaptur|D|H-OH-9|6t|fg|du|6i.1fr.an.0.3v.31m.3z2.6.7.i.c.3.6s.3.1.1.2.2.4.0.5m
M|Donald S. Beyer, Jr.|D|H-VA-8|5h|az|ds|5b.20t.6s.0.3s.0.0.2.5.4h.l.7.f6.i.1.0.2.5.2.0.5n
M|Mike Levin|D|H-CA-49|7r|gm|dr|6f.1mh.4r.f.3h.5r.3y.0.8.2k.c.3.6o.7.0.0.1.6.0.2.5o
M|Brad Finstad|R|H-MN-1|k4|fj|dr|8k.vg.bm.w.24.97.420.1.3.3y.i.3.13.c.0.0.3.2.0.0.5p
M|Randy Feenstra|R|H-IA-4|lw|dt|dq|4a.27n.gb.0.42.25.0.2.2.62.8.6.9e.e.0.0.2.1.e.0.5q
M|Debbie Dingell|D|H-MI-6|8v|7j|dq|7f.17l.9d.1i.2h.3.0.5.9.5z.8.5.2s.6.x.8.2.4.0.0.5r
M|Richard Blumenthal|D|S-CT|ar|d1|do|7t.1cc.2d.0.22.0.0.d.a.bi.a.e.7y.0.0.0.5.0.5.0.5s
M|Dina Titus|D|H-NV-1|d2|ci|dn|b9.l5.4t.0.2z.ih.1.6.8.4t.p.e.1x.4.0.0.2.3.s.0.5t
M|Neal P. Dunn|R|H-FL-2|gu|at|dm|53.1zq.9v.k.4t.0.0.3.5.6h.8.3.41.g.3.2.2.2.2i.0.5u
M|Greg Stanton|D|H-AZ-4|7d|a9|dm|8m.11o.63.0.2w.ms.23.3.2.1r.e.a.3v.d.1z.3x.3.1.0.0.5v
M|Kat Cammack|R|H-FL-3|r5|m|dj|5s.1no.90.4k.3k.46.0.3.2.4b.b.3.19.i.0.0.2.2.1.0.5w
M|Dan Crenshaw|R|H-TX-2|ms|4y|dg|99.un.8o.m.2f.tl.bd.1.0.95.d.3.2p.i.4.3.2.2.e.0.5x
M|Daniel Meuser|R|H-PA-9|ls|ai|df|6s.1ey.95.0.2o.0.0.4.5.1w.a.5.4o.a.v.b.2.1.5.7.5y
M|Glenn Thompson|R|H-PA-15|l7|ck|df|51.1wc.fj.3.3s.43.2.1.2.fw.4.0.6e.1c.0.0.2.6.0.0.5z
M|Angus S. King, Jr.|I|S-ME|dz|66|df|76.1ak.a5.4.3a.g.0.4.5.33.h.d.9r.0.m.v.4.1.0.0.60
M|Josh Hawley|R|S-MO|np|4n|df|9r.pq.2g.7w.1m.v6.aj.4.3.94.b.5.3k.0.1.0.4.0.0.0.61
M|Jim Jordan|R|H-OH-4|mp|dy|de|1o.40u.az.ff.4w.4.4.2.6.2.b.3.6k.20.0.0.2.0.0.1.62
M|Seth Moulton|D|H-MA-6|9g|59|dc|9y.w9.2w.1.1u.1rb.1pq.1.7.17.m.9.1e.b.4.8.3.5.1j.1.63
M|Chris Van Hollen|D|S-MD|8j|ds|dc|96.v6.19.81.1t.0.0.8.b.8t.n.q.2s.0.0.0.4.1.2.0.64
M|Greg Landsman|D|H-OH-1|93|bo|dc|61.1qp.7l.0.6j.1fk.vf.0.2.2e.6.3.70.j.t.j.1.1.s.0.65
M|Michael T. McCaul|R|H-TX-10|bu|6f|db|a7.sm.50.0.2c.t.0.3.9.4u.11.k.94.r.0.0.2.2.2o.0.66
M|Donald Norcross|D|H-NJ-1|c9|6u|da|91.ws.7r.9.1v.2.0.8.9.3y.e.9.76.d.2.0.2.2.20.0.67
M|Raphael G. Warnock|D|S-GA|57|6o|d9|5v.1tb.o.63.2x.bq.0.2.5.37.a.a.pd.0.0.0.4.1.0.0.68
M|Troy Balderson|R|H-OH-12|l9|en|d8|3e.2nq.ea.0.4x.2.0.3.0.3q.b.1.36.v.0.0.1.4.a.0.69
M|Chuck Grassley|R|S-IA|6n|8w|d7|9b.109.1p.1t.1y.j.0.c.f.b6.9.a.4t.0.0.0.6.0.0.0.6a
M|W. Gregory Steube|R|H-FL-17|dx|27|d6|7d.1bi.6o.c.40.0.0.3.3.53.f.8.1u.s.0.0.2.3.0.1.6b
M|William R. Timmons IV|R|H-SC-4|f7|gs|d5|6o.1gd.84.f.2w.1ve.0.4.4.1l.8.4.3z.9.1.2.2.1.2.0.6c
M|Jared Moskowitz|D|H-FL-23|ff|ac|d3|97.yr.4l.13.37.1vm.adn.1.1.14.f.h.8q.c.1u.3q.3.1.j.0.6d
M|Rick W. Allen|R|H-GA-12|ej|78|d3|8y.yf.6m.0.1q.0.0.6.4.5j.b.2.2k.i.10.2n.2.3.0.0.6e
M|Mazie K. Hirono|D|S-HI|5e|9w|cz|6b.1ll.83.0.3n.2.0.7.5.3m.f.9.1t.0.0.0.5.1.0.0.6f
M|Trent Kelly|R|H-MS-1|oc|9h|cw|4x.263.6t.0.2z.0.0.4.8.2d.m.0.3u.2.0.0.3.1.3.0.6g
M|Tommy Tuberville|R|S-AL|lg|4c|cw|82.19s.2c.m.2e.3i.5.4.1.3k.b.c.2x.0.21.df.5.0.0.0.6h
M|Mark E. Amodei|R|H-NV-2|dv|54|cv|8e.153.4t.3.1s.0.g.3.7.c2.a.3.1w.9.1.0.2.6.0.0.6i
M|Rand Paul|R|S-KY|d4|5a|cv|9x.v7.2i.1j.1j.2n.0.9.c.47.f.c.32.0.0.0.4.0.0.0.6j
M|Gabe Amo|D|H-RI-1|4q|9b|cu|2i.3k6.87.0.8z.22.0.2.3.10.h.5.b1.6.0.0.3.2.0.0.6k
M|Brad Sherman|D|H-CA-32|4j|ea|cu|a2.ru.67.0.17.r2.0.c.4.1e.p.a.2n.0.0.0.2.5.0.0.6l
M|John H. Rutherford|R|H-FL-5|pg|79|cu|5f.1ye.73.0.35.2j.0.3.2.1r.d.2.5f.h.2.0.1.2.i.0.6m
M|John R. Moolenaar|R|H-MI-2|k2|it|ct|55.1x2.bf.4.3b.2.0.2.3.4o.9.7.59.n.0.0.2.2.6.0.6n
M|Ted Lieu|D|H-CA-36|k|a0|cs|7o.12r.6w.6u.2h.2y.0.3.3.2c.l.b.9b.o.0.0.2.4.7.0.6o
M|Austin Scott|R|H-GA-8|kw|f5|cs|8d.14w.59.0.1u.47.2.4.9.n.k.0.34.l.7.2.4.3.8.0.6p
M|Charles E. Schumer|D|S-NY|b1|8h|cs|8f.16k.37.0.1i.0.0.x.n.48.d.d.5q.0.0.0.2.0.f.0.6q
M|Ben Cline|R|H-VA-6|pe|ga|cr|6g.1io.87.0.32.4g.0.0.4.2s.e.2.19.j.0.0.4.2.v.1.6r
M|Nick LaLota|R|H-NY-1|r6|s|cr|5c.1s4.82.69.3h.3k.146.0.2.2u.9.5.37.a.0.0.2.4.s.0.6s
M|Cory A. Booker|D|S-NJ|6a|cf|cq|cg.9m.51.2z.1m.3.0.a.8.9v.w.k.p.0.5.4.4.3.2.0.6t
M|James E. Clyburn|D|H-SC-6|8b|6i|cp|4d.29c.du.0.3p.2.0.6.8.n.e.5.9d.6.2.0.1.2.0.0.6u
M|Pete Stauber|R|H-MN-8|nj|ba|cp|6n.1bj.by.1l.3c.d.go.0.3.4f.7.3.29.n.1.1.3.5.9.0.6v
M|Stephanie I. Bice|R|H-OK-5|p4|5l|cp|47.2cy.b5.u.4f.2l.0.3.0.27.7.3.34.i.0.0.2.1.h.1.6w
M|Jim Costa|D|H-CA-21|80|6p|cp|8l.xy.9s.4.2b.0.0.7.7.2d.p.6.2a.h.1.0.2.4.g.0.6x
M|Eric Sorensen|D|H-IL-17|5f|5v|cl|5t.1t3.7j.5.4s.qc.2f.0.3.1z.9.3.2w.7.1.0.2.0.0.1.6y
M|Kim Schrier|D|H-WA-8|n|n|ci|63.1nx.a0.0.5p.8r.0.1.4.2x.9.0.3k.n.0.0.1.2.4.0.6z
M|Mike Flood|R|H-NE-1|cm|gz|ch|74.19m.bd.w.2z.5e.243.1.1.38.7.1.2n.m.1.0.1.2.0.0.70
M|Vince Fong|R|H-CA-20|ih|79|cg|52.20h.b7.0.4y.fm.0.2.1.1q.2.2.56.g.c.0.3.1.7.0.71
M|Harriet M. Hageman|R|H-WY-0|gh|3s|cf|7w.13y.6n.3q.2f.uk.0.0.3.3e.5.4.2n.f.1e.0.3.3.b.0.72
M|Pete Sessions|R|H-TX-17|m4|93|ce|ao.or.59.0.1x.1.0.b.6.1v.l.6.3y.f.14.1b.2.3.0.0.73
M|Gabe Evans|R|H-CO-8|54|ek|cd|6t.17w.b9.4o.3k.2wu.h4w.0.1.41.4.0.2c.d.0.0.2.1.0.0.74
M|Scott Fitzgerald|R|H-WI-5|r6|n|cd|46.2hk.8o.0.3u.5a.0.1.2.3l.5.3.3c.e.0.0.2.2.1j.0.75
M|James Comer|R|H-KY-1|bs|5c|c9|5i.1tv.ah.6.39.0.0.2.4.3g.7.2.4g.1f.4.6.2.3.0.0.76
M|Nikki Budzinski|D|H-IL-13|5l|58|c8|3y.2hx.bz.g.6k.jz.0.0.2.1o.8.3.55.i.0.0.2.1.0.0.77
M|Patrick Ryan|D|H-NY-18|4d|df|c7|77.1ev.45.1f.3q.1uu.1z.0.1.1a.g.n.bv.6.a.0.2.1.0.0.78
M|Vicente Gonzalez|D|H-TX-34|7m|bs|c6|7i.142.dc.c.2y.2hs.666.0.7.p.9.b.6e.8.0.0.1.3.1.0.79
M|Adriano Espaillat|D|H-NY-13|6l|89|c5|8r.12s.3t.0.2i.3us.t0.1.4.2e.a.8.eo.4.0.0.1.4.0.0.7a
M|John Hoeven|R|S-ND|pa|84|c5|9h.y8.2t.18.1o.0.0.9.6.78.d.8.3f.0.0.0.4.0.5.0.7b
M|Russell Fry|R|H-SC-7|oo|cr|c4|57.20e.7e.6.4h.vy.0.0.3.2h.7.3.6e.7.0.0.2.2.c.0.7c
M|Ralph Norman|R|H-SC-5|ab|3t|c1|e1.6i.w.0.i.ed.3w8.5.4.1m.g.3.k.j.e.0.3.3.0.0.7d
M|Celeste Maloy|R|H-UT-2|nb|4a|c0|3d.2sn.9u.2.3s.13q.93.0.1.1q.6.2.14.a.0.0.2.1.4.0.7e
M|Byron Donalds|R|H-FL-19|m7|8m|bz|94.yp.3v.23.22.0.e.3.5.4w.8.4.d9.b.f.9.2.4.0.0.7f
M|Brendan F. Boyle|D|H-PA-2|ax|bt|bz|68.1m7.a3.0.3v.4c.0.0.5.1m.e.a.6c.d.1.0.2.5.2b.0.7g
M|Raul Ruiz|D|H-CA-25|8g|f9|bz|7q.16w.9h.0.2w.0.0.6.4.6f.7.4.5m.e.0.0.1.2.9.0.7h
M|Nathaniel Moran|R|H-TX-1|o8|m|by|7c.1as.7k.p.3g.5n.0.0.1.3l.d.a.49.f.0.0.3.1.19.1.7i
M|Erin Houchin|R|H-IN-9|k5|54|bu|4i.23g.bc.62.43.0.1d.2.1.3k.6.1.1m.i.0.0.3.2.n.0.7j
M|Dusty Johnson|R|H-SD-0|n6|gg|bs|7u.13h.ak.m.2y.3h.0.1.2.6k.a.0.1t.m.0.0.3.4.1.0.7k
M|Marie Gluesenkamp Perez|D|H-WA-3|80|fn|bs|6d.1go.6l.5a.52.1o4.9oy.0.0.3j.3.3.o.8.0.0.1.3.0.0.7l
M|Diana Harshbarger|R|H-TN-1|22|fo|bq|5l.1sl.af.5.3f.e.0.2.2.5i.7.2.p.a.0.0.1.3.e.0.7m
M|Emanuel Cleaver|D|H-MO-5|53|b7|bp|9k.ve.6a.0.1n.6j.0.7.6.1s.7.6.5k.d.1.0.1.3.0.0.7n
M|Troy A. Carter|D|H-LA-2|8d|96|bp|49.2az.br.1o.4i.0.0.0.4.1u.c.0.7d.q.0.0.2.4.c.1.7o
M|Marilyn Strickland|D|H-WA-10|4v|59|bp|5y.1rc.7h.0.4a.aw.0.0.4.15.8.d.5x.j.0.0.2.3.1g.0.7p
M|Rudy Yakym III|R|H-IN-2|91|hq|bn|4l.203.d2.6o.4r.5c.0.1.0.2t.8.3.u.b.0.0.1.1.a.0.7q
M|James R. Baird|R|H-IN-4|r8|4x|bm|d7.a5.2z.0.u.es.5k.2.4.3x.p.5.14.t.0.0.3.2.3.0.7r
M|Steny H. Hoyer|D|H-MD-5|7h|cr|bk|6m.1e6.64.4w.1w.2.0.e.a.b.b.2.64.j.1.0.1.0.y.0.7s
M|Robert C. "Bobby" Scott|D|H-VA-3|ee|55|bh|bg.m7.2s.0.1w.0.0.4.8.4t.a.0.3z.r.4.0.2.4.0.1.7y
M|Joyce Beatty|D|H-OH-3|lu|b1|be|7e.184.af.0.2k.1.0.5.6.x.c.5.9o.6.5.0.1.3.6.1.82
M|Bill Foster|D|H-IL-11|43|2r|b4|a9.o6.8s.0.1t.2v.s.8.a.1p.9.1.0.9.0.0.2.2.0.1.8f
M|Mark Alford|R|H-MO-4|o2|8x|b3|6h.1jz.6k.0.3k.0.0.2.1.1u.c.2.2s.f.3.1.2.2.l.1.8j
M|Steve Cohen|D|H-TN-9|j7|3h|az|c7.ez.3v.0.1i.0.0.5.4.3c.e.a.55.8.k.2.2.4.1s.1.8l
M|Mike Collins|R|H-GA-10|k2|g1|a2|c3.df.4q.18.14.1tz.b4o.0.1.4p.7.1.u.6.0.0.3.2.0.1.9f
M|Lloyd Doggett|D|H-TX-37|f8|dl|9y|db.bm.x.0.q.0.0.6.8.3n.b.5.1m.3.7.23.3.2.m.1.9m
M|Cliff Bentz|R|H-OR-2|kf|41|9p|6p.1hf.7f.0.3v.0.0.0.3.28.5.2.23.8.c.1.2.3.0.1.9v
M|Monica De La Cruz|R|H-TX-15|az|fh|9o|a6.ni.84.25.1a.1ev.8ro.2.2.19.3.1.0.3.0.0.2.2.0.1.9w
M|Janelle S. Bynum|D|H-OR-5|b5|g6|9j|6w.1fx.75.1.5h.3tr.1uw.0.1.j.4.1.w.5.0.0.1.1.0.1.9z
M|Roger Williams|R|H-TX-25|ig|4e|9f|bt.hd.47.d.1c.d.0.2.1.76.5.0.1j.9.c.4.2.1.0.1.a3
M|Carlos A. Gimenez|R|H-FL-28|hq|38|9c|b3.mi.3i.1i.18.0.0.3.4.16.j.9.30.c.2.0.3.4.1c.1.a5
M|Glenn Ivey|D|H-MD-4|n7|44|8w|7j.1f6.2b.0.2s.5.0.1.0.10.8.4.62.d.5.0.2.2.5.1.ag
M|Adam Gray|D|H-CA-13|51|cq|8p|8c.113.8m.j.3n.1by.352.0.0.u.3.1.p.3.1.0.2.0.6.1.am
M|Abraham J. Hamadeh|R|H-AZ-8|qj|fl|8m|dz.5b.22.9.p.fy.gs.2.3.1p.2.c.0.6.0.0.2.0.0.3.aq
M|Andy Biggs|R|H-AZ-5|nw|fl|8m|em.2i.3.0.b.0.0.2.4.6k.a.1.f.j.2.0.2.3.0.1.as
M|Sanford D. Bishop, Jr.|D|H-GA-2|m|26|7x|8v.w4.9n.1.1g.5.0.2.3.c.a.1.bz.a.0.0.1.4.0.1.bg
M|Jimmy Patronis|R|H-FL-1|ko|4a|7f|al.ry.2d.d.1x.1y8.1a.0.0.d.4.0.97.3.b.0.2.0.4.1.by
M|Russ Fulcher|R|H-ID-1|6t|19|7e|cc.ew.3f.0.17.0.0.2.5.29.a.3.5.4.0.0.2.2.b.1.c0
`;
const RSB = `
M|Danny K. Davis|D|H-IL-7|2a|3p|6x|dr.7f.1i.0.l.1d.0.4.1.1z.a.0.0.2.0.0.1.4.0.1.cd
M|Nikema Williams|D|H-GA-5|o|55|6a|c9.es.3x.0.15.6.0.1.3.21.6.0.1t.8.0.0.1.3.0.1.cy
M|Marlin A. Stutzman|R|H-IN-3|oz|h7|5x|ct.ew.a.h.1q.ax.0.1.1.g.4.1.5.f.0.0.2.0.0.1.da
M|David J. Taylor|R|H-OH-2|el|4c|5u|dj.8b.2q.0.y.1l.2.0.1.1s.7.2.10.5.8.1o.2.0.0.1.df
M|Mike Kennedy|R|H-UT-3|oc|4h|5l|8q.137.3x.3.2i.6.0.0.1.13.4.0.f.1.0.0.3.1.8.1.do
M|Frederica S. Wilson|D|H-FL-24|2g|do|59|e3.5s.18.0.j.0.0.2.2.1q.6.0.32.5.0.0.2.5.0.2.dz
M|Gilbert Ray Cisneros, Jr.|D|H-CA-31|de|dx|4g|cl.fw.13.0.1c.7.1.0.0.7.0.d.k.4.6r.5e.2.4.0.1.ec
M|Alan Armstrong|R|S-OK|o5|5b|33|ep.1m.0.0.8.0.0.0.0.k.0.0.0.0.2z.36.2.0.0.2.eo
M|Kelly Morrison|D|H-MN-3|na|4k|2s|ei.20.1m.0.7.1.0.0.0.v.3.1.0.2.d.q.2.1.7.1.eq
L|John Breaux|D|Crossroads Strategies, LLC|ci|aq|mc|1.nd.l5.nx.4.35u.1f.3s.t.7u.h.1ec.z.0.0.2.k.0.5.0.0.2
L|John Gonzalez|D|Tiber Creek Group|ba|7x|m6|2.ob.5k.ow.0.55f.1c.2s.5.1ji.1t.1wy.8s.1.1.0.6h.1.2.0.1
L|Jose Borjon|D|Akin Gump Strauss Hauer & Feld|dp|da|lw|3.pj.7.q6.0.8cg.2v.2u.11.171.1r.6z.22.1.3.0.1w.1
L|Jeffrey Miller|R|Miller Strategies, LLC|k0|br|lt|4.ox.1d.p1.0.110i.6h.1f.1v.4ir.2v.7np.1wl.0.0.2.50.1
L|Nadeam Elshami|D|Brownstein Hyatt Farber Schrec|af|8y|ln|5.pl.6.q0.0.693.3y.31.1h.fu.17.js.5e.0.4.0.1j.1
L|Landon Stropko|R|Invariant LLC|l3|ar|ll|6.p1.13.px.0.4lo.1b.24.m.qq.15.ko.3w.3.d.0.0.0.0.4
L|Israel Klein|D|Klein/johnson Group|9p|7q|ld|7.p0.16.pu.0.2yo.1g.29.x.1f5.25.nh.6m.2.0.0.29.1
L|Heather McHugh|D|Resolution Public Affairs, LLC|9g|96|lc|8.p8.k.pq.0.3li.13.1t.5.la.o.j6.4g.3.2.0.1u
L|Ryan Berger|R|Navigators Global LLC (Formerl|ht|d3|l7|9.oa.5y.p8.0.3eb.18.2q.t.7l.j.5z.17.4.0.0.0.2
L|Andrew Usyk|D|Brownstein Hyatt Farber Schrec|aa|83|l2|a.pg.c.pu.0.4xq.33.2y.1b.h0.14.e9.54.3.0.0.5.1.0.0.0.4
L|Virgil Miller|D|Akin Gump Strauss Hauer & Feld|7r|aw|l2|b.o6.7j.og.0.57e.28.29.h.9n.w.4a.2m.3.0.0.a.0.0.0.1.0.0.0.1
L|Karissa Willhite|D|OGR|ak|8c|l0|c.o5.86.or.0.3yu.1q.4x.p.15w.1r.cy.3m.2.0.0.a.0.1
L|Anne Macmillan|D|Invariant LLC|av|ct|kx|d.p6.r.q3.0.5mr.17.1g.i.xx.22.2pp.3n.2.1.0.a.0.0.1.0.3
L|Michael Robinson|R|Mehlman Consulting, Inc.|gs|6f|kw|e.nj.hx.oc.0.3b8.4c.dh.14.o4.n.3c.17.0.3.0.0.0.5
L|Kevin Casey|D|S-3 Group|ch|86|kv|f.ox.1e.pt.0.382.1e.u.4.u7.16.co.3h.5.0.0.1o
L|Marne Marotta|R|Arnold & Porter Kaye Scholer L|jh|9f|kv|g.p1.14.pa.0.1z0.1b.12.1f.1j5.4c.bi.42.3.0.0.z.1
L|Lauren Aronson|D|Mehlman Consulting, Inc.|9j|77|kv|h.nw.ca.oi.0.39l.3y.d8.13.q3.1j.c6.24.0.2.0.5.0.0.3.0.4.0.0.1
L|Sandra Alcala|D|Avoq, LLC|a1|cm|kt|i.of.43.p6.0.2aq.s.14.c.f5.q.ds.2i.3.o.0.23
L|Zachary Pfister|D|Brownstein Hyatt Farber Schrec|bl|b7|ks|j.ov.1p.of.0.5z3.3b.2i.1c.7w.z.am.3t.3.0.0.2.1
L|ANN Jablon|D|Capitol Counsel LLC|bd|99|ks|k.p0.18.py.0.5g2.24.3p.g.mi.18.8m.31.1.0.0.a.2
L|Stuart Chapman|D|Thorn RUN Partners|ad|9c|ks|l.oe.4j.oo.0.4dy.x.1g.7.r0.16.bg.4e.4.0.0.c
L|Todd Wooten|M|Holland & Knight LLP|es|7s|kr|m.ow.1g.op.0.43h.1q.20.q.p3.27.78.1i.2.0.0.0.1.1.0.0.1
L|Edward Ayoob|D|Barnes & Thornburg, LLP|bj|by|kp|n.og.3t.og.0.2pj.r.1j.m.1s9.4m.en.4y.1.0.0.2d.2
L|Matt Bravo|R|S-3 Group|j7|9o|kp|o.p2.12.px.0.5v2.28.u.4.uq.o.fp.4x.3.0.0.0.2
L|Pamela Smith|D|Tarplin, Downs & Young, LLC|aa|af|ko|p.oi.3e.or.0.4g4.1y.2i.c.1dq.12.mq.9f.1.0.0.37.0.1
L|Rachel Miller|D|Forbes-Tate|bs|95|ko|q.nt.d7.od.0.3um.1b.2e.i.f4.n.6y.3f.2.0.0.a.1
L|Thomas Andrews|R|Squire Patton Boggs|gf|bj|kn|r.oe.4i.oi.0.6nu.2f.x.11.d0.o.98.4y.2.0.1.0.2.2
L|Jerome Murray|D|OGR|87|7g|kl|s.oh.3i.pm.0.32s.1b.4d.m.ke.1e.4s.x.3.1.0.5
L|Sudafi Henry|D|Thegroup DC, LLC|8f|ar|kl|t.p8.q.q4.0.4ir.r.y.7.1cx.1c.na.at.2.0.0.f.1.0.0.0.4
L|Joel Bailey|D|BGR Government Affairs|db|b2|kl|u.ob.5i.ok.0.5j3.25.4.r.d5.11.8w.2m.2.4.0.u.2.0.0.0.1
L|Paul Edattel|R|Todd Strategy Group|fp|cp|kk|v.od.4l.oz.0.6ei.2m.2b.8.31m.2l.xa.b9.1.0.0.1j.0.0.1
L|Dean Aguillen|D|OGR|9d|7i|kj|w.oj.3a.po.0.379.1a.3w.l.p0.19.3p.15.1.1.0.m
L|Christopher McCannell|M|Grayrobinson PA|ag|a2|ki|x.oq.2b.p0.0.1qs.11.19.o.w4.2l.xh.1v.5.0.0.a.0.1.0.0.0.0.0.0.8
L|Lindley Sherer|R|Invariant LLC|kb|5o|ki|y.o2.9b.oo.0.1dz.h.2l.8.3cd.1i.ls.2i.3.0.0.2s
L|Christopher Davis|D|Capitol Hill Consulting Group|cc|b4|ki|z.n0.r0.n9.0.2nk.r.i.b.4g.8.6e.o.2.1.0.f.0.3.0.0.0.0.1.0.23
L|William Moschella|R|Brownstein Hyatt Farber Schrec|ie|be|ki|10.om.2t.oq.0.517.22.1x.y.ji.1y.ku.56.1.0.0.a.2
L|Paul Bock|D|Thorn RUN Partners|a3|ch|kg|11.o7.77.og.0.2yx.t.q.6.yk.1b.br.3r.1.0.0.1e.0.4
L|Mark Pryor|D|Brownstein Hyatt Farber Schrec|c5|7y|kf|12.na.m8.mz.0.1i9.1j.14.x.7d.r.rd.3d.0.0.2.a.2.0.0.0.1
L|Kyle Nevins|R|Harbinger Strategies, LLC|lp|8w|kf|13.o9.69.ow.0.6go.23.3x.e.154.1g.c7.6h.2.0.0.0.1
L|John O'Neill|R|Colton Street Group|ks|6b|ke|14.nr.dz.oo.0.821.1m.1e.a.jm.q.3j.15.1.1.0.0.1.2
L|Elizabeth Murray|D|Tarplin, Downs & Young, LLC|8e|cg|kd|15.ot.1t.ps.0.4qp.20.2k.b.dm.p.32.r.1.7
L|Emily Katz|D|VAN Scoyoc Associates|d8|7e|kc|16.os.23.p2.0.1ww.q.1c.8.rk.o.1ma.3p.3.0.0.p
L|James Ryan|D|Avoq, LLC|cs|7o|kc|17.ne.ke.o2.0.3od.t.19.c.9o.e.q5.q.1.1.0.x.0.1.0.0.0.0.1
L|Jeffrey Shapiro|R|Tiber Creek Group|ic|9w|kc|18.ok.32.pl.0.3ee.w.4w.s.j4.r.3w.24.2.0.0.0.0.1.0.2.0.0.0.0.2c
L|John Reising|R|Brownstein Hyatt Farber Schrec|hu|cu|kb|19.ox.1f.pj.0.3cp.3c.1k.1h.94.13.3v.1f.3.0.0.0.1.0.0.0.2
L|ED Pagano|D|Akin Gump Strauss Hauer & Feld|dx|8u|kb|1a.p8.o.ov.0.6hd.2h.33.r.10m.1d.lw.7e.0.2.0.1o
L|Brandt Anderson|R|Brownstein Hyatt Farber Schrec|e3|bl|kb|1b.pc.i.ps.0.411.2c.10.17.bu.1a.7z.3g.4.0.0.0.1.0.0.0.3
L|Zachary Mallove|D|Mehlman Consulting, Inc.|9r|6u|ka|1c.nu.cu.p2.0.3fb.4d.dt.14.4s.l.44.b.1.0.0.2k
L|Travis Johnson|R|1607 Strategies, LLC|jf|bs|ka|1d.ny.b6.oe.0.2jr.11.16.o.4bj.2f.1em.ik.3.0.0.k
L|Elizabeth Kelley|D|The Duberstein Group Inc.|9i|ak|ka|1e.nx.bm.oi.0.3jg.14.i.k.r0.v.gx.2h.3.0.0.2i
L|Jerr Rosenbaum|R|Penn Avenue Partners|gg|9j|ka|1f.ot.1x.pw.0.4s2.14.2b.w.t9.u.37.2o.4
L|Mary Stanton|D|Invariant LLC|9a|az|k9|1g.oa.62.ou.0.443.r.3d.p.3ct.2n.1dg.dh.0.2.0.aq
L|Nichole Distefano|D|Mehlman Consulting, Inc.|92|70|k9|1h.no.fh.oe.0.3rz.4k.du.15.cr.14.7s.10.1.0.0.1y
L|Steve Stombres|R|Harbinger Strategies, LLC|j2|ay|k8|1i.o8.6u.ov.0.6rx.24.3z.e.yq.1e.cd.3l.1.0.0.1e
L|John Weber|R|Monument Advocacy|m3|f6|k8|1j.lo.1if.op.0.2fv.t.1v.o.4q.f.0.0.3.0.0.0.0.7
L|Drew Griffin|R|Invariant LLC|iw|e9|k7|1k.ov.1o.pr.0.3mt.1e.3c.m.ms.15.d2.2g.3
L|Thomas Davis|R|Holland & Knight LLP|me|cw|k7|1l.o0.a8.o2.0.2xk.r.g.g.ba.q.64.2z.0.1.2.0.1.3
L|Logan Hollers|D|Invariant LLC|6j|bb|k6|1m.oi.3g.pp.0.3nn.10.1o.e.b4.19.6q.l.2.0.0.a.0.0.0.0.6
L|Chris Miller|R|Crossroads Strategies, LLC|l7|9s|k5|1n.n4.p8.oc.0.47x.2e.6s.13.c6.n.24.7.3.1
L|Jonathan Hiler|R|Miller Strategies, LLC|g3|bv|k4|1o.p2.z.py.0.901.1k.u.14.im.y.iz.4l.3.0.0.0.1.0.0.0.0.0.0.1
L|William Miller|R|American Gaming Association|fr|dg|k4|1p.mv.tm.mc.0.1ky.1.s.a.3x.6.dk.3k.0.4.0.1k.0.5.0.0.0.0.0.1.z
L|Mike McKay|D|Empire Consulting Group|ae|aw|k4|1q.p8.m.q4.0.4on.14.r.n.29s.1v.3ec.ah.1.0.0.uk.1.0.0.0.0.0.0.0.2v
L|SAM Geduldig|R|Cgcn Group, LLC|jd|bi|k4|1r.o4.89.oo.0.3c5.1t.95.a.2ij.1p.zq.5w.1.0.0.a.1
L|Ryan Mulvenon|D|Cassidy & Associates, Inc.|7y|9l|k3|1s.ot.1v.pr.0.4e7.10.1s.l.md.n.5w.2r.2.0.0.0.0.0.1
L|Andrea Larue|D|NVG, LLC|81|9y|k3|1t.nq.em.o6.0.2df.j.1w.6.sw.20.h4.3n.1.1.0.2a
L|Tucker Shumack|R|OGR|gl|7n|k3|1u.o1.9m.on.0.3th.1h.5f.o.xo.17.gc.2r.2.1
L|JAN Beukelman|D|Tiber Creek Group|ah|6v|k3|1v.m8.172.mv.0.1qk.p.3a.e.4g.g.4q.d.3.0.0.z.0.0.0.0.9
L|Naveen Parmar|D|Mehlman Consulting, Inc.|ct|a8|k3|1w.n6.oe.of.0.24p.40.c7.10.3a.j.16.f.3.0.0.5.0.0.0.0.2
L|Langston Emerson|D|Mindset Advocacy, LLC|6u|9l|k3|1x.nz.ao.oh.0.2uy.1b.m.e.1o8.1h.p7.4h.2.0.0.7w.0.0.0.0.1
L|Kevin O'Neill|R|Arnold & Porter Kaye Scholer L|cp|d1|k2|1y.of.46.ok.0.2v9.14.3i.x.2tf.3d.jt.47.0.0.0.6r.1.2.0.1
L|BEN Miller|D|Kadesh & Associates, LLC|6f|dw|k2|1z.my.ry.oq.0.2gg.t.39.h.5z.g.o.2.2.0.0.i
L|Jane Lucas|R|Alston & Bird LLP|f6|cp|k2|20.pi.9.q0.0.5hk.1u.1c.n.ra.16.bx.3w.1.0.0.5.0.0.2
L|Marc Lampkin|R|Brownstein Hyatt Farber Schrec|gu|7a|k2|21.oq.2a.ov.0.634.2h.1x.1h.116.1i.s8.8a.0.0.0.2j.1.2.0.0.1.0.0.1
L|David Bridges|R|Capitol Counsel LLC|jv|93|k1|22.ow.1i.pq.0.351.16.20.a.12k.15.e4.6x.2.0.0.0.1
L|Zachary Rudisill|R|Akin Gump Strauss Hauer & Feld|ja|82|k1|23.op.2i.ov.0.aqg.20.1m.h.w5.17.ng.6d.3
L|David Olander|R|Capitol Counsel LLC|jg|9t|k0|24.nx.bk.oj.0.32s.16.2v.a.1ci.1f.55.5x.2.0.0.0.1
L|Michael Gaffin|D|The Smith-Free Group, LLC|b5|aa|k0|25.lo.1ia.mu.0.1x3.o.3w.b.3c.d.1d.2.5.m.0.i
L|Sarah (Beatty) Rogers|R|Navigators Global LLC (Formerl|fj|au|k0|26.m9.16m.o6.0.3me.14.2s.r.8m.o.5.2.3.1.0.0.1.0.0.1.0.0.1
L|John Christie|D|The Smith-Free Group, LLC|1j|ct|k0|27.ni.ip.os.0.26j.t.58.a.5e.v.2x.8.2.0.0.a
L|Tyler Stephens|R|Fierce Government Relations|gi|8j|k0|28.oc.52.om.0.432.2s.8l.17.w5.t.ho.27.0.2.0.f.0.0.0.0.1
L|Scott Riplinger|R|Cgcn Group, LLC|hj|8e|jz|29.o0.9z.oj.0.40m.1v.9l.c.jl.w.id.9c.2
L|Corey Malmgren|D|Tiber Creek Group|bv|am|jz|2a.o2.9c.oq.0.7c6.19.3j.5.lz.y.9v.2i.1.0.0.p.0.0.0.0.1
L|Emily Kirlin|R|Tiber Creek Group|ki|an|jz|2b.nw.c4.p2.0.3c3.z.3e.e.5p.h.1y.u.3
L|Salim Alameddin|R|Crossroads Strategies, LLC|jc|cl|jz|2c.no.f6.p4.0.5tq.3c.89.16.3e.i.1x.8.2
L|Alanna Temme|R|LMH Strategic Solutions|gy|bh|jy|2d.o8.6n.og.0.4zx.1j.2y.5.gc.h.7l.1v.1.0.0.0.0.0.2
L|Jennifer Latourette|R|VAN Scoyoc Associates|km|7u|jy|2e.n9.mu.nj.0.21i.i.3m.f.9z.l.2v.1m.2.0.0.f.0.0.0.0.3
L|Elizabeth Stanley|D|Resolution Public Affairs, LLC|99|7z|jy|2f.ou.1s.pn.0.35u.z.1q.5.eb.1a.40.13.3.1
L|Kevin Yoder|R|Venture Government Strategies|gq|bw|jy|2g.mo.x2.pr.0.5jp.1b.3f.u.ae.1d.d.0.1.0.2.0.0.0.0.0.1
L|Manny Rossman|R|Harbinger Strategies, LLC|kj|7d|jy|2h.nc.lj.ow.0.6dw.23.3x.e.158.1i.2x.1.2.1
L|Milan Dalal|D|Tiger Hill Partners LLC|7j|c2|jy|2i.ow.1h.ps.0.4nd.s.3.1.gi.l.9y.41.2.0.0.s.1.1.0.0.1
L|Mark Rayder|R|Alston & Bird LLP|g5|eq|jy|2j.od.4m.ok.0.2ye.1a.3f.d.213.35.6q.3n.2.1
L|Sarah Egge|D|Splitoak Strategies LLC|bc|ao|jx|2k.nw.bu.ok.0.3jb.h.20.7.rl.1c.1ft.1e.1.0.0.p.0.0.1.0.1
L|TOM Tilton|D|Troutman Strategies|5m|7u|jx|2l.nn.g2.ny.0.2tu.1a.1a.r.87.v.35.x.2.0.0.f
L|Warren Tryon|R|Capitol Counsel LLC|e0|a5|jx|2m.o7.7a.oq.0.3jt.1b.33.h.2fm.29.14a.cf.1.1.0.0.1
L|Joshua Hurvitz|D|NVG, LLC|71|ai|jx|2n.nw.bs.ok.0.3gy.q.2u.d.qb.1v.7a.23.1.0.0.1y.0.0.0.0.1
L|VEN Neralla|D|Federal Street Strategies, LLC|9i|cn|jw|2o.ns.dp.p4.0.30k.q.19.6.5s.u.1m.1.4.0.0.5.0.0.0.0.1.0.0.0.w
L|Shannon Finley|D|Capitol Counsel LLC|b9|8b|jv|2p.o1.9o.op.0.4sp.20.4v.h.yw.u.183.1q.0.0.0.2j.1.0.1.0.1
L|Emily Murry|R|Tarplin, Downs & Young, LLC|i6|a8|jv|2q.p8.p.pw.0.5u2.27.2a.c.ks.u.7d.25.2
L|Norm Coleman|R|Hogan Lovells Cadwalader US LL|kg|99|ju|2r.mw.tb.no.c.4f9.1h.o.v.44.9.3m.j.0.0.2
L|David Thomas|D|Mehlman Consulting, Inc.|8k|7t|ju|2s.p0.15.pw.0.3ny.4i.dt.14.wg.22.op.3h.0.1.0.z.0.1
L|Matthew Johnson|R|Klein/johnson Group|gd|b2|jt|2t.ov.1n.pn.0.31q.1h.29.x.we.w.1lz.5o.1.0.0.a.1
L|Elizabeth Maier|R|Brownstein Hyatt Farber Schrec|fz|7p|jt|2u.o0.a9.nz.0.31e.19.28.q.6o.y.9d.3i.1.0.0.0.3
L|Scott Gelbman|D|K&L Gates, LLP|7o|9u|jt|2v.p0.19.pb.0.2sb.26.2w.12.az.18.8q.30.1.0.0.p.0.0.0.0.2
L|Andrew McKechnie|R|Tiber Creek Group|k0|ba|js|2w.ne.k6.oa.0.3m3.p.26.7.ec.k.32.w.2.0.0.0.0.1.0.1
L|Kristina Dunklin|R|Forbes-Tate|e8|bz|js|2x.ns.dx.pc.0.3lj.1u.38.g.80.m.16.a.2.0.0.2
L|Robert Babcock|R|Axadvocacy Government Relation|ju|9l|jr|2y.nx.bh.oj.0.3xj.1c.3m.f.na.u.91.2o.2
L|Natalie Farr Harrison|R|Avoq, LLC|kv|b5|jr|2z.o1.9x.ok.0.3bk.1l.1b.l.13a.1e.lk.3p.4
L|Marc Numedahl|D|Crossroads Strategies, LLC|cj|62|jq|30.nk.hi.p7.0.3kh.1w.5b.12.8m.d.19.5.2
L|Ashli Scott Palmer|D|Resolution Public Affairs, LLC|8y|8k|jq|31.o4.8t.p0.0.36k.10.1q.5.7q.b.2o.e.1.4.0.0.0.0.0.0.3
L|Matthew Leffingwell|R|Tiber Creek Group|f1|7c|jq|32.nc.lk.o3.0.38y.10.2p.c.cg.h.37.17.3
L|Jonathan Kott|D|Capitol Counsel LLC|bf|bj|jq|33.mh.114.nw.0.254.y.g.9.20.a.z.4.5.0.0.k.1
L|MJ Kenny|D|Kountoupes Denham Carr & Reid|8u|76|jp|34.ny.b3.p9.0.44e.16.1s.o.5f.l.8e.5.1.0.0.14
L|Michael Long|D|S-3 Group|bm|8g|jp|35.nv.cf.ov.0.2pk.10.m.2.58.l.ae.f.1.1.0.5y.0.0.0.1
L|SAM Olswanger|R|Akin Gump Strauss Hauer & Feld|kt|8z|jp|36.ps.3.qb.0.7z9.35.5n.15.2d2.1r.ju.an.0.2.0.0.1
L|Philip English|R|Arentfox Schiff LLP|ir|cv|jp|37.mw.t7.n2.0.167.x.41.x.uo.1w.ae.5u.0.0.2.5.1
L|Greg D'angelo|R|The Nickles Group, LLC|i8|92|jp|38.ne.kh.nw.0.319.s.35.h.7o.i.8a.22.0.3.0.2.0.0.1
L|Elizabeth Greer|D|Forbes-Tate|c7|9c|jp|39.o6.7w.oq.0.5g8.29.2x.f.mi.1e.e6.57.1.0.0.5.1.0.0.0.1
L|Lori Denham|D|Kountoupes Denham Carr & Reid|9s|9n|jp|3a.o7.7b.or.0.3qf.13.12.c.1mx.23.1mp.66.1.0.0.k.0.0.1.1
L|Daniel Ziegler|R|Williams And Jensen, PLLC|i3|b3|jp|3b.ol.2y.oz.0.27j.1r.14.n.e6.n.7c.27.2.0.0.a
L|Charlotte Ivancic|R|Tarplin, Downs & Young, LLC|iv|9v|jp|3c.nu.cp.of.0.6uv.2c.2b.c.d4.g.5c.k.2.0.0.0.0.0.0.0.3
L|Alexander Perkins|D|Mehlman Consulting, Inc.|an|69|jp|3d.ny.b1.pi.0.4ui.4h.dr.15.6q.x.12.g.1.0.0.2.0.1
L|Oscar Ramirez|D|Fulcrum Public Affairs LLC|6l|b0|jp|3e.os.20.pl.0.2k8.1f.9.h.1m3.1k.en.4r.3.0.0.17
L|James Moran|D|Moran Global Strategies, Inc.|7f|6k|jp|3f.o1.9k.o2.0.2bk.c.0.1.ow.14.74.1u.0.0.2.3h.2.1.0.0.0.0.0.0.2
L|Christopher Matthiesen|D|Federal Hall Policy Advisors|50|48|jo|3g.ny.ax.pb.0.4ln.1c.19.g.6t.f.28.f.3.0.0.0.0.0.0.0.1
L|Brian Greer|D|Empire Consulting Group|at|7s|jo|3h.oi.3h.pq.0.2zi.y.k.m.16o.1l.3w.q.4.0.0.0.0.1
L|Michael Williams|D|Forbes-Tate|74|bp|jo|3i.no.fe.p7.0.47b.24.2z.i.5z.f.z.c.2
L|Shimon Stein|R|S-3 Group|kf|af|jo|3j.oe.4k.p6.0.29l.1o.1i.e.kc.x.6i.2s.2.0.0.0.1
L|Melissa Edwards|R|Missy Edwards Strategies, LLC|g8|al|jo|3k.mu.tu.nx.0.348.e.6h.4.a6.e.8g.2.1.0.0.0.0.3
L|Helen Tolar|R|Mehlman Consulting, Inc.|ef|5z|jo|3l.nx.bq.p0.0.3hz.4d.df.15.50.f.2x.r.1.1
L|Jason Gleason|D|Crossroads Strategies, LLC|az|7z|jo|3m.np.f3.oa.0.4wg.2u.7r.y.9v.h.6j.2f.1.1
L|Russell Sullivan|M|Brownstein Hyatt Farber Schrec|d6|bq|jo|3n.ol.2u.ot.0.7f4.2q.19.x.nc.1j.8h.31.0.1.0.k.1.1.0.0.3
L|David Schwietert|R|Akin Gump Strauss Hauer & Feld|kd|7y|jn|3o.o1.9w.oi.0.2xv.16.1a.l.2s.c.3q.v.1.0.0.0.0.0.8
L|Jennifer Olson|R|Tiber Creek Group|jo|8b|jn|3p.n7.nu.o4.0.544.1d.2q.c.6j.f.4q.e.1.0.0.0.1.1
L|JAY Sulzmann|R|Penn Avenue Partners|k1|a4|jn|3q.nr.e3.oe.0.4by.1a.2q.w.a8.x.8m.1s.2
L|Caitlin VAN Sant|D|Mehlman Consulting, Inc.|8h|88|jn|3r.mq.vu.nt.0.33z.3w.d6.13.54.n.1x.a.1.0.0.p
L|Tripp McKemey|R|Brownstein Hyatt Farber Schrec|kz|74|jn|3s.oa.5u.p6.0.2xq.1v.1c.y.66.16.1o.i.3
L|John Steitz|R|Ridgeline Advocacy Group LLC|l8|8y|jm|3t.op.2j.pk.0.347.1g.1e.x.lv.s.dg.2i.2.1
L|Benjamin Klein|D|Invariant LLC|9c|c7|jm|3u.ol.30.on.0.3vz.1k.3h.w.sh.1f.p1.3z.1.0.0.a
L|Olivia Kurtz|R|S-3 Group|ig|8k|jm|3v.o2.9d.p9.0.5tl.1k.z.5.6a.b.1p.15.3
L|Edward Royce|R|Brownstein Hyatt Farber Schrec|h5|97|jk|3w.of.41.ok.0.2yh.1a.8.13.1xz.2p.7p.3t.0.0.2.0.1.1
L|Christopher Buki|R|S-3 Group|le|bn|jk|3x.nn.g9.o8.0.2it.23.1w.e.q4.1q.7e.1w.3
L|Christopher Wilcox|D|Williams And Jensen, PLLC|a4|8h|jk|3y.o4.8d.ob.0.3s6.1q.3t.l.a7.z.1fg.1y.1.1
L|Dennis Cardoza|M|Foley & Lardner LLP|5v|a5|jk|3z.og.3s.of.4.2m5.1e.4.b.1z4.4j.7n.38.0.0.2.1y
L|Jeffrey Strunk|R|Forbes-Tate|ga|cl|jk|40.nl.gy.o4.0.3cl.1p.2y.8.b9.i.5k.3d.2
L|Jeffrey Carroll|D|Capitol Counsel LLC|bx|8u|jj|41.ok.36.py.0.576.21.40.l.lw.1a.1k.14.1.0.0.0.1.0.0.0.1
L|Margaret Joseph|D|Tarplin, Downs & Young, LLC|as|bg|jj|42.l1.1wh.lz.0.4be.1w.2l.c.f.3.k.0.3.0.0.0.0.1.0.0.1
L|Joseph Eannello|R|Capitol Counsel LLC|hd|bb|jj|43.mt.ur.o2.0.4i6.21.41.m.5k.k.i.q.2.0.0.0.0.0.0.0.0.0.1
L|Benjamin Quayle|R|Venture Government Strategies|j4|c0|jj|44.mu.tv.o4.0.3rf.y.20.n.8m.j.u.e.0.0.2
L|Joseph Britton|D|Pioneer Public Affairs|ad|d7|jj|45.ol.2w.pi.0.2kd.l.a.8.us.1e.7b.1y.3.0.0.p.0.0.0.0.0.0.0.1
L|Ivelisse Porroa-Garcia|D|Crossroads Strategies, LLC|aq|ef|jj|46.n4.ow.oe.0.2sp.1q.6o.10.22.i.d.0.2
L|Gordon Bates|R|Akin Gump Strauss Hauer & Feld|c0|a0|jc|4s.pb.j.ps.0.35a.13.3c.q.164.1r.k6.26.1.0.0.0.1
L|Carlisle Clarke|R|VAN Scoyoc Associates|mf|91|jb|4x.nq.ea.o2.c.2kb.s.2s.9.hs.s.6i.16.1
L|Daniel Farmer|D|BGR Government Affairs|8b|ah|j4|5v.pg.a.q2.0.5y1.20.d.m.wc.1e.go.2m.2.0.0.5.0.0.0.0.2
L|JON Porter|M|Porter Group, LLC|fc|8n|j2|69.lv.1ei.m2.c.qa.e.7.9.z1.v.5b.10.0.3.2.1u.0.1
L|William Wichterman|R|Covington & Burling LLP|m8|4j|ip|87.mp.wl.ms.6.37r.a.e.h.1y.4.2q.y.1.0.0.0.4
L|Mark Warren|R|Brownstein Hyatt Farber Schrec|g7|de|il|8q.pi.8.py.0.5xr.27.13.z.je.1f.a1.4v.1
L|Erskine Wells|R|BGR Government Affairs|kh|a1|ii|96.pl.5.q4.0.5u4.1u.0.u.1bt.1m.18c.66.1.2.0.0.2
L|Ryan Leavitt|R|Barker Leavitt, PLLC (SKA MR.|mm|5q|ia|b3.n2.py.p8.c.32j.m.1.l.a0.d.5.3.5
L|Chris Jahn|R|American Chemistry Council|ft|5t|i8|bf.mi.10f.ls.c.4yk.1.64.u.p.1.6e.55.0.0.0.0.0.0.0.0.0.5.0.1
L|Remy Mason|D|BGR Government Affairs|cl|9v|i8|bn.pg.b.q2.0.5jt.1y.5.q.js.1g.j8.2k.2.0.0.0.0.0.0.0.1
L|Robert Goodlatte|R|Goodlatte Group, LLC F.k.a. Ro|ok|fe|i7|bx.k7.2el.n7.8.1g3.5.27.7.be.1y.0.0.0.0.2
L|Joseph LAI|R|BGR Government Affairs|kk|cb|i3|d1.pf.d.pw.0.4ay.1k.0.q.sb.10.1d2.6p.1.3.0.0.1.0.0.0.1
L|Collin Peterson|M|The Peterson Group Inc|h8|ax|i0|dd.k2.2h2.m4.c.r2.c.26.3.nr.19.p.0.0.0.2
L|Tola Thompson|D|Ballard Partners|5s|ca|hz|dv.lp.1i6.mu.4.2fu.18.2.u.2c.8.1t.1.1.1.0.p.1.0.0.0.1
L|Kate Hull|R|Fierce Government Relations|il|87|hy|e3.nw.cc.ok.4.4i5.2f.9j.x.mk.p.8r.1s
L|TED Lehman|R|Todd Strategy Group|i3|c1|hw|ej.q0.1.ps.0.3yy.22.1y.d.m6.w.ds.2q.0.1
L|SYD Terry|D|BGR Government Affairs|b3|e0|ht|ey.pd.g.pz.0.3qb.1g.1.r.ts.1t.a8.2g.2.2
L|Jonathan Heafitz|R|Pharmaceutical Care Management|mb|9z|hl|hd.pd.f.oy.0.7x8.1.4j.6.1cc.3o.eq.4o.0.0.0.a.0.0.0.0.0.0.0.1
L|Carlos Trujillo|R|Continental Strategy, LLC|go|4h|hi|i5.oo.2l.ob.g.9b2.26.0.y.eh.9.k8.53.0.0.0.0.1.1.0.0.0.0.1
L|James Brandell|R|John Hancock Life Insurance Co|lp|3h|hh|ig.mc.145.m8.4.1l4.i.1c.k.30.6.14.13.1
L|Scott Mason|U|Holland & Knight LLP|mr|6l|hb|ki.lc.1p5.kw.g.1l4.p.1b.i.h.3.2o.1b.0.0.0.0.1
L|Shawn Donilon|R|National Association Of Broadc|ip|dq|h1|oh.pw.2.pj.0.4ls.1.2b.4.8w.d.7x.2i.0.0.0.0.0.0.0.0.1.0.0.1
L|Shannon Kellogg|R|Amazon.com Services LLC|ka|8f|gx|pq.na.m6.my.o.1mo.1.1w.t.62.i.69.2p.0.0.0.0.0.0.0.0.7
L|John Leganski|R|Harbinger Strategies, LLC|ln|6a|gx|pv.lo.1ig.mq.1.5lw.20.3k.d.u.5.p.8
L|Timothy Costa|R|Continental Strategy, LLC|jx|c3|gx|pz.od.4o.pf.8.556.14.0.v.8u.d.1w.k.1
L|Natalie McIntyre|R|Miller Strategies, LLC|be|6h|gs|s4.lj.1kx.n0.4.1kx.v.5.w.1t.4.a.3.2
L|Travis Lucas|R|Lucas / Compton|kx|fp|gr|sl.o6.7p.op.c.28i.d.0.1.dy.8.48.1g.1
L|Matthew Haller|R|International Franchise Associ|nx|5z|gk|w6.la.1qh.k6.c.19u.1.14.5.p.1.46.2f.0.0.0.0.0.1.0.0.0.2.0.3
L|Leslie Belcher|M|Steptoe LLP|hb|7n|gi|x2.po.4.pw.0.3mh.v.1.m.ve.27.cb.1e.0.0.0.f.1
L|Tracie Pough|D|Ballard Partners|58|7t|g4|13x.lo.1ij.n9.8.1fl.t.2.n.20.a.f.1.1.0.0.0.1
L|Truman Reed|R|Akin Gump Strauss Hauer & Feld|du|er|g0|16a.gk.4n7.fl.8.1d1.10.d.n.0.0.b.6.2.2
L|Rick Zampelli|R|Cornerstone Government Affairs|k9|ej|fz|16o.mp.w3.nn.c.24o.18.6.i.9q.u.1g.n
L|Scott Kamins|R|Kamins Consulting|pd|fi|fy|177.lh.1mb.mh.o.1vx.a.9.3.2c.8.9.2
L|Terry Campbell|R|Nasdaq, Inc.|gc|7k|fx|17r.mi.10u.m1.c.2c2.1.o.3.z.4.34.21
L|Christopher Lacivita|R|Checkmate Government Relations|h2|dw|fw|18a.kp.246.lz.x.8bu.37.3.15.u.1.2.7.0.0.0.0.0.0.0.0.0.0.0.0.p
L|Paul Richman|D|Insured Retirement Institute|46|4q|fu|1a0.l6.1tc.k3.4.10o.1.5n.5.f.3.u.q.0.0.0.0.0.0.1.0.0.0.0.1
L|Matthew Forck|M|Ameren Services|q4|8a|fq|1c6.n0.r3.mh.4.2l7.1.y.1.19.6.4t.25
L|Joseph Devooght|R|Textron Inc.|cy|5i|fq|1c7.mm.y1.m3.c.2ur.1.0.0.w.3.3u.1v.1
L|Michael Galano|U|Holland & Knight LLP|kq|6y|fo|1dm.gb.4ui.eq.c.1sg.f.17.h.0.0.z.g.0.0.0.0.2.0.0.0.5
L|Jameel Aalim-Johnson|D|Nasdaq, Inc.|5z|98|fn|1du.n7.nh.mz.6.2c2.1.o.3.4c.6.41.1l
L|Theodore Okon|R|Community Oncology Alliance|3p|eq|fl|1f6.pc.h.ox.0.5d9.1.7.2.1w0.24.46.23.0.0.0.0.0.0.0.0.0.0.0.1
L|Craig Carbone|R|Continental Strategy, LLC|cf|30|fj|1g4.lm.1jn.m0.4.2on.q.0.m.a.1.4g.2.1
L|William Walters|R|Select Medical Holdings Corpor|cn|ee|fe|1j8.pe.e.ow.0.5k0.1.0.1.2n4.18.64.29.0.0.0.a.0.1.0.0.0.0.0.0.2s
L|Robert Porter|R|Capitol Hill Policy Group LLC|jr|fo|ev|1xh.j2.308.mb.2.1bf.d.22.o.5u.8
L|Cameron Krier Massey|M|Cameron Krier Massey, Inc. DBA|i2|es|es|1zp.h7.43i.jv.c.ku.2.u.9.28.3.0.0.1
L|Kent Hance|R|Hance Scarborough|ka|ce|er|20o.ln.1iw.lc.c.hs.e.5.c.we.14.zb.92.0.0.0.a
L|Mike Carr|D|Boundary Stone Partners|pi|4l|eq|213.lg.1n7.lv.6.1v1.i.2.l.14.5.28.3.0.1
L|JOE Ellis|R|BGR Government Affairs|i0|fb|en|23v.ma.160.m8.4.ry.l.0.f.3m.6.33.17.1
L|Michael Doyle|D|K&L Gates, LLP|5b|e5|ed|2c9.ke.2a2.jr.c.i8.f.j.j.1m.6.1t.14.0.0.1
L|George Sorial|R|Javelin Advisors LLC|p9|ed|ec|2d2.id.3ed.le.c.1e0.9.0.a.2i.2.0.0.0.0.0.0.3
L|Thomas Kahn|D|The Cormac Group, LLC|ai|cs|e9|2f7.l3.1v6.l7.c.gx.a.e.6.rz.y.sx.b.0.0.0.0.0.0.0.0.8
L|Peter Grollman|M|The Children's Hospital Of Phi|fv|du|e4|2k0.k2.2gt.kh.c.o4.1.x.7.2d.6.1r.4
L|John Tanner|D|Bridgeway Advocacy|l1|2f|e4|2k2.g6.4yz.ih.2.gs.6.1.2.k.2.0.0.0.0.2.0.3
L|Paul Feenstra|D|Paccar Inc|cc|45|e2|2lr.ky.1yb.kz.c.1sq.1.1.g.k.2.k.a.0.0.0.0.0.0.1.1.2
L|Laramie Adams|U|Texas Farm Bureau|es|gx|dv|2rc.gm.4l5.f5.o.2dz.1.7.0.0.0.i.7.0.0.0.0.0.0.0.0.1.0.0.1
L|Todd Askew|U|American Medical Association|p5|3f|du|2se.eb.6hi.f8.c.2kn.1.cv.16
L|Lori Laudien Ziebart|M|Ziebart Consulting, LLC|lv|9q|ds|2u4.k6.2ex.lr.c.nc.1.c.2.z2.m.5.0.0.0.0.0.0.0.0.0.0.0.0.1
L|Matthew Shapanka|U|Covington & Burling LLP|96|68|dr|2vd.jm.2pu.jy.4.1fz.2.9.a.4.3.i.0.0.0.0.0.0.0.0.0.1.0.0.0.2
L|Wayne Pacelle|M|Animal Wellness Action|82|84|dp|2wg.l5.1tw.kb.8.94.1.1c.c.1sw.42.2s.24.0.0.0.0.0.0.0.0.0.0.0.1
L|Thomas Fletcher|R|Blue Cross And Blue Shield Ass|n2|81|dh|34t.do.74e.eb.4.q4.2.ax.7.0.0.0.0.1.0.0.0.0.0.0.0.2
L|Brad Close|U|Nfib (National Federation Of I|c0|2h|dg|35p.e1.6r6.ew.8.1zx.2.4e.d
L|Kevin Conlon|D|Conlon Public Strategies|3v|4w|de|37i.lj.1l3.lb.2.jq.6.0.b.hs.p.95.2s.0.0.0.u.0.0.0.0.3
L|Christopher Kearney|U|The Ferguson Group, LLC|ja|g3|dc|39g.dg.7ch.ev.c.1y8.t.19.n
L|Regan Beck|U|Texas Farm Bureau|fs|hl|d9|3bu.go.4iv.f5.c.2dz.1.5.0.0.0.l.8.0.0.0.0.0.0.0.0.0.0.0.1
L|Natalie Torentinos|U|National Association Of Childr|fm|fe|d8|3d3.dz.6tr.f5.c.2ej.1.2b.g.0.0.0.0.0.0.0.0.0.0.0.1
L|MAX Richtman|U|National Committee To Preserve|dl|gc|d4|3ha.dz.6ts.cv.14.nu.1.4t.c.0.0.1.0.0.0.0.0.0.0.0.0.0.0.0.1
L|Kelly Bobek|U|Volvo Group North America, LLC|l2|gk|d0|3ln.fa.5o0.dn.c.zf.1.1f.6.0.0.f.6.0.0.0.2.0.0.0.0.1
L|VIN Weber|R|Mercury Public Affairs, LLC|n9|93|cy|3n6.hi.3w5.ka.c.hj.5.d.3.5d.6
L|Patrick Flood|R|Cornerstone Government Affairs|kk|8q|cp|3wx.ka.2ce.ks.8.me.h.1.a.3h.e.p.c
L|Anthony Wilkinson|U|National Association Of Govern|oy|av|ch|465.dh.7bx.e7.o.1bd.1.12.2
L|Mike Conaway|U|Conaway Graves Group, LLC|qd|a6|c3|4lp.c5.8yu.d3.c.qh.9.2.1.0.0.0.0.0.0.2
L|Haley Olchyk|U|Nextera Energy, Inc.|y|eh|by|4rq.eq.63t.fl.c.3m0.1.0.j.0.0.0.0.0.0.0.0.0.0.1
L|Manuel Espina|U|Continental Strategy, LLC|g4|he|bu|4w1.dv.6xu.f0.o.26b.9.0.4
L|Steve Stivers|R|Ohio Chamber Of Commerce|im|e2|bh|5b6.hz.3lk.g5.4.0.1.4.5.c6.g.6f.22.0.0.2
L|Jamie Dangers|U|Susan B Anthony List|nr|l|bd|5ex.c9.8u3.cj.c.jy.1.8d.2.0.0.0.0.0.1
L|Sean McCarty|U|Helena Agri-Enterprises, LLC|l3|1v|bd|5f4.gi.4o4.iy.c.11i.1.0.2.5.1
L|Jeff Duncan|U|Covenant Government Affairs, L|ac|ei|as|61c.h4.45l.h5.4.9v.a.0.9.a.2.8.4.0.1.1.0.0.0.0.0.0.0.1
L|Mark Bowersox|U|Manufactured Housing Institute|nc|g3|aa|6m0.f2.5ud.br.c.d2.1.2.c.0.0.57.35.0.0.0.0.0.0.0.0.0.0.0.1
L|Maryanne Dunlap|U|Chattem, Inc D/b/a Opella|oj|ec|a2|6ua.cj.8gg.dn.c.z0.1.8.1
L|Denise Edwards|U|National Children's Alliance|r7|23|9t|750.d2.7t2.ec.c.1eu.1
L|Heather Ansley|U|Paralyzed Veterans Of America|br|49|9b|7q1.a0.cbo.aa.c.50.1.iy.j.0.0.0.0.0.0.0.0.0.0.2.0.b.1.1.1
L|Steve Symms|U|Parry, Romani, Deconcini & Sym|oq|8l|99|7ro.bv.9cg.ca.8.h8.5.0.1.0.0.0.0.0.0.0.0.2.1
L|Laura Hall|D|Bipartisan Policy Center Actio|r|5l|97|7tu.by.98o.cu.4.ni.1.0.0.0.0.0.0.1.0.0.0.0.0.0.0.0.0.0.1
L|Tiernan Sittenfeld|U|League Of Conservation Voters|61|h8|93|7yr.bq.9kw.bs.4.5g.1.80.u.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.1
L|LIZ Clark|U|International Health Racquet &|60|89|92|7z4.cm.8co.b4.o.8w.1.6.0.0.0.9.4.0.0.0.0.0.0.0.0.0.0.3
L|Mini Timmaraju|U|Reproductive Freedom For ALL|p|5q|91|80u.bf.a1f.9r.4.3b.1.4a.d.0.0.w.0.0.0.0.p
L|Alisa Casavant|U|Arthritis Foundation|5x|o|8m|8g5.b6.aea.bu.c.dk.1.n.8
L|David Bradley|U|David A. Bradley|b2|h4|89|8ul.c0.96b.cx.c.o9.1.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.1
L|JT Young|U|Ford Motor Company|lm|1x|83|90k.bu.9e4.c0.o.eu.1.0.e
L|Daniel Zimmerman|U|Boundary Stone Partners|at|3q|7z|94e.be.a3g.c3.4.fp.b.4.a.0.0.0.0.0.0.0.0.0.0.0.0.0.0.2
L|Josh Winegarner|U|Texas Cattle Feeders Associati|fd|hf|7w|97x.b9.aah.b1.c.8c.1.d.f
L|Monica Reid|U|National Fair Housing Alliance|ov|33|7s|9c2.am.ba3.b2.c.8o.1.d.2.0.0.0.0.0.0.0.0.0.0.1
L|TOM Luce|U|TOM Luce Consulting|nt|bo|7h|9nn.ed.6f4.g2.4.32.1.0.0.k.3
L|Fred Wertheimer|U|Democracy 21|5d|4o|7g|9pr.a9.bve.am.c.6e.1.12.e.0.0.0.0.0.0.0.0.0.0.0.0.2
L|Dustin Bryant|U|The Texas A&M University Syste|c3|g8|7a|9wc.ax.ast.bh.c.b5.1.5.1.0.0.0.0.0.0.0.0.0.0.0.0.2
L|Ryan Whitehouse|U|Illinois Agricultural Associat|78|40|72|a3v.ci.8im.aq.8.6w.1.0.2.0.0.2.0.0.0.0.0.0.0.0.0.1
L|Zachary Hartman|U|Ducks Unlimited, Inc|lt|1o|60|b7x.a7.bzr.aj.c.60.1.2.7.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.1
L|Katy Button|U|Georgetown University|eg|ha|5u|be8.bp.9mk.ci.c.0.1.0.0.2.1.0.0.0.0.0.0.0.0.1
L|Francis Bradley|U|Electricity Canada (Formerly K|mx|go|5r|bgk.ag.bjy.av.c.7l.1.0.3
L|ROB Wallace|U|ROB Wallace Group, LLC|pk|f4|5e|btj.am.b9g.b3.4.8r.1.0.2
L|Steven Winberg|U|Net-Negative Co2 Baseload Powe|ox|ak|4s|cf3.9z.cdp.9x.c.3r.1.0.0.0.0.c
L|DAN Stein|U|Federation For American Immigr|r4|fu|44|czc.8j.eya.8a.c.d.1.e.0.0.0.0.0.0.1.0.0.0.0.0.1
L|Thomas Porter|U|Iraq And Afghanistan Veterans|m|2b|3t|d95.8h.f0l.88.o.a.1.9.2
L|Nikki McKinney|U|Democracy Forward|2w|21|3q|db9.91.e3f.8y.e.1e.1.1
L|Bill Woolf|U|Woolf Strategic Solutions Grou|nm|eq|2o|e9l.8c.f9x.81.c.3.4
`;
const RSC = `
L|Patricia Miller|U|American Wild Horse Campaign|hp|gp|2d|ejc.8i.ezm.89.c.b.1.0.4
L|Garrett Harencak|U|Harencak Consulting|63|6e|1o|f3s.7z.g0p.7k.c.0.1
K|American Petroleum Institute|U||df|a4|oq|1.nzw.60.3b.b6s.1v.9.0.0.0.6.7.t
K|National Association Of Realtors|U|501(c)(6)|ap|c4|oe|2.5g40.4r.2u.moy.5.5.0.0.0.0.0.15
K|American Chemistry Council|U||cj|73|o9|3.1kls.6i.3b.s2.1c.9.0.0.0.1.1.w
K|AFL-CIO|U||76|dv|o8|4.8do.dh.66.1mx.d.7.0.0.0.4.4.n
K|Southern Company|U||it|90|o3|5.13f1.16.v.2s.k.5.0.8.d.0.0.g
K|American Fuel And Petrochemical Manufacturers|U||b6|c5|nm|6.w6w.1x.19.gj.11.4.0.0.0.2.2.4
K|Johnson & Johnson|U||ds|au|nj|7.w80.2u.1l.35.9.1.0.g.i.8.9.e
K|American Civil Liberties Union|U||7l|dq|nj|8.6gd.fo.6j.a0.6.j.0.0.0.1.1.18
K|Association Of American Railroads|U||e4|ay|nj|9.hb3.3l.22.rs.3.d.0.0.0.1.1.4
K|Microsoft|U||gw|7x|nd|a.103w.40.29.f.2.6.m.s.10.0.0.y
K|Doordash|U||c5|bu|n6|b.94c.1z.1i.u5.4.1.0.2.0.0.0.f
K|CVS Health|U||bq|9e|n3|c.zdr.1k.x.10y.1.5.0.6.7.6.6.7
K|League Of Conservation Voters|U|501(c)(4)|83|fv|n1|d.33e.a6.4w.1gn9.b.0.0.0.0.0.0.v
K|International Association Of Fire Fighters|U||bh|cz|mo|e.2av.4t.34.up.2.9.0.0.0.2.2.x
K|General Motors|U||cr|9g|mh|f.1mf2.26.1f.64.3.0.0.1.3.0.0.i
K|National Nurses United|U||4m|c8|mf|g.1va.3k.20.5o1.4.1.0.0.0.3.3.g
K|American Federation Of Teachers|U||7i|e6|mc|h.4ce.gu.6v.7n.3.2.0.0.0.0.0.j
K|Elevance Health, Inc.|U||f3|bi|mb|i.pf5.2c.19.8k.1.3.0.4.2.2.2.7
K|Pfizer Inc|U||bb|9s|m9|j.169t.2i.1i.2x.2.0.0.e.e.5.5.g
K|Valero Energy Corporation|U||iy|db|m7|k.9om.n.i.6y.5.0.0.4.1.0.0.c
K|American Federation Of State County And Municipa|U||7a|f1|m6|l.7gw.e8.5x.6yf.2.0.0.0.0.0.0.2
K|Altria Client Services LLC|U||cm|bf|m5|m.1cx8.1q.11.ghk.2.0.0.0.0.1.1.c
K|American GAS Association|U||js|6i|m2|n.4fg.1h.y.u.7.a.1.0.0.1.1.7
K|American Exploration & Production Council|U||k6|di|ln|o.659.1h.w.2s.a.1.0.0.0.0.0.a
K|Duke Energy Corporation|U||ho|80|lm|p.qxq.48.2d.0.8.5.0.1.c.0.0.i
K|United Airlines, Inc.|U||c9|7o|ll|q.jf6.16.t.1c.4.1.0.1.1.0.0.8
K|Meta Platforms, Inc.|U||jb|6y|ll|r.2711.2y.1s.4v.0.2.0.11.x.0.0.s
K|Communications Workers Of America|U||8w|3b|lk|s.5hz.3a.1z.dmv.0.5.0.0.0.1.1.i
K|Safari Club International|U||my|c8|li|t.370.m.f.3v.4.3.0.0.0.0.0.4
K|National Education Association|U||7u|ee|lh|u.95g.cm.5b.b9.2.0.0.0.0.3.3.g
K|Intel Corporation|U||gx|6t|lh|v.hyy.1m.12.5.5.2.0.d.a.0.0.i
K|National Community Pharmacists Association|U||b0|7h|lg|w.4lc.30.1k.rs.1.3.0.0.0.0.0.i
K|Biotechnology Innovation Organization|U||8n|9p|lg|x.r9j.7i.3f.p.3.3.0.0.0.4.5.q
K|Poet LLC|U||h0|cc|lg|y.bx1.15.n.el.3.0.0.0.0.1.2.e
K|The Boeing Company|U||eu|6x|le|z.15i6.38.1u.0.5.3.0.g.h.0.0.u
K|Federation Of American Hospitals|U||bn|e3|lb|10.bj6.2t.1k.m.5.0.8.0.0.a.c.5
K|Coinbase, Inc.|U||al|dd|l9|11.fff.l.i.29wt.0.9.0.0.0.1.1.e
K|Delta AIR Lines|U||dw|b8|l8|12.lww.3o.26.z.3.0.0.1.1.1.1.p
K|Vertex Pharmaceuticals|U||em|bd|l5|13.h9y.16.v.8c.1.0.0.4.4.3.3.e
K|The Home Depot|U||cx|8q|l4|14.cd0.1p.16.1e.0.5.0.t.w.1.1.r
K|Human Rights Campaign|U||fe|7b|l4|15.2s7.em.4x.r.4.2.0.0.0.1.1.l
K|Airlines For America|U||hx|8r|l2|16.4me.1s.16.a.d.c.0.0.0.2.2.9
K|American Property Casualty Insurance Association|U||fg|9i|l0|17.lf6.bb.5d.d7.0.4.0.0.0.0.0.d
K|Bristol Myers Squibb|U||er|b0|kx|18.sma.1w.16.a.5.0.0.5.4.6.7.4
K|American Israel Public Affairs Committee|U|501(c)(4)|b7|43|kx|19.9nh.7o.32.vmw.0.1.0.0.0.0.0.8
K|Service Employees International Union|U||7k|8i|kv|1a.1cm.h.d.8w.4.2.0.0.0.2.2.1
K|GUN Owners Of America Inc|U||8a|4d|ku|1b.6q3.fc.5n.109.0.2.0.0.0.0.0.4
K|Xcel Energy Inc|U||k7|6s|kt|1c.74e.6z.35.0.6.2.0.2.4.0.0.4
K|National Mining Association|U||e2|5p|ks|1d.9bx.7t.38.0.16.6.1.0.0.1.1.n
K|Wells Fargo & Company|U||66|8s|kq|1e.e05.k.f.32.0.3.0.7.f.0.0.b
K|Edison Electric Institute|U||g0|80|ko|1f.xlw.6l.3s.0.v.7.0.0.0.1.1.b
K|National Association Of Manufacturers|U||8s|6l|kn|1g.quq.32.28.0.g.k.0.0.0.5.5.1p
K|American Hospital Association|U||ej|85|km|1h.23im.7q.3e.0.e.7.0.0.0.b.d.r
K|Laborers' International Union Of North America|U||ia|3i|kl|1i.4zg.11.p.858.0.2.0.0.0.3.3.8
K|International Brotherhood Of Teamsters|U||b9|4u|kk|1j.4bb.51.33.1e.1.9.0.0.0.1.1.c
K|Advanced Micro Devices (AMD)|U||ea|8g|kk|1k.dgg.i.c.rs.0.1.0.i.h.0.0.n
K|RAI Services Company|U||bg|c6|kk|1l.pxf.k.g.u34.1.0.0.0.0.0.0.c
K|National Association Of Home Builders|U||di|5m|kj|1m.blh.2q.1z.0.j.h.0.0.0.2.2.p
K|National Rural Electric Cooperative Association|U||gb|ff|kj|1n.den.3u.21.0.m.8.0.0.0.0.0.6
K|American Society Of Anesthesiologists|U||77|6z|kj|1o.3hq.2j.1t.5f.1.2.0.0.0.4.4.g
K|Alkermes, Inc.|U||ew|90|kj|1p.f3m.1g.w.1g.2.0.0.1.0.0.0.c
K|Siemens Corporation|U||he|68|kh|1q.cwq.w.m.16.3.1.0.0.0.0.0.10
K|American Trucking Associations|U||hd|57|kh|1r.8ti.a0.4l.0.9.8.0.0.0.0.0.j
K|Davita|U||fn|bg|kh|1s.gqs.z.i.2s.2.0.0.0.1.1.1.7
K|AT&T|U||g5|65|kg|1t.14sy.49.2f.28.0.0.0.r.11.0.0.s
K|Everytown For GUN Safety Action Fund|U||la|dm|ke|1u.7iu.2w.1r.gn8.0.0.0.0.0.0.0.7
K|National Retail Federation|U||7e|63|kb|1v.rfi.3d.22.0.8.4.0.0.0.0.0.z
K|Phillips 66|U||jh|7r|ka|1w.j42.2f.1i.0.i.0.0.5.3.0.0.v
K|Alliance For Automotive Innovation|U||mh|76|ka|1x.ifh.17.u.0.r.b.0.0.0.2.2.g
K|American Forest & Paper Association|U||ha|6k|k9|1y.9h4.21.1i.0.f.5.0.0.0.2.2.g
K|Fedex Corporation|U||ib|5r|k9|1z.14uv.5a.30.0.7.0.0.3.3.0.0.c
K|Environmental Defense Action Fund|U|501(c)(4)|al|eu|k7|20.5kk.1l.13.m9o.0.0.0.0.0.0.0.h
K|Advanced Medical Technology Association (Advamed|U||ec|cd|k7|21.31q.d.9.rs.2.1.0.0.0.1.1.e
K|Council For Innovation Promotion (C4ip)|U||o1|ad|k5|22.1oa.19.t.1hh.0.3.0.0.0.0.0.1
K|American Benefits Council|U||ar|61|k5|23.7bj.4k.2o.0.5.6.0.0.0.3.3.g
K|Unitedhealth Group|U||eo|9x|k4|24.y2y.u.m.q.0.5.0.6.1.7.8.9
K|Juul Labs|U||96|cg|k4|25.7to.b.8.xh.2.0.0.0.0.0.0.5
K|Bank Of America Corporation|U||cr|6b|k2|26.9w4.1a.x.2d.0.0.0.a.12.1.1.9
K|Conocophillips|U||jk|dt|k2|27.n02.1e.x.0.9.0.0.4.5.0.0.h
K|Archer Daniels Midland Company|U||bz|7f|k1|28.ewe.x.k.2s.1.0.0.2.1.0.0.l
K|Amgen|U||dh|9y|k0|29.17t2.41.1y.0.3.0.0.9.c.6.7.7
K|Associated Builders And Contractors Inc|U||66|b3|k0|2a.866.64.3e.0.k.2.0.0.0.1.1.s
K|Charles Schwab & Co., Inc.|U||ld|e0|jz|2b.960.k.e.8s.0.0.0.6.m.0.0.7
K|American Hotel & Lodging Association|U||e7|72|jy|2c.ahb.2h.1o.0.4.5.0.0.0.0.0.j
K|American Airlines, Inc.|U||ht|9r|jy|2d.nmz.1q.15.0.4.1.0.1.3.0.0.g
K|National Pork Producers Council|U||c4|et|jy|2e.70y.1a.t.0.7.8.0.0.0.3.3.d
K|Interstate Natural GAS Association Of America|U||js|6w|jx|2f.5s0.1o.13.0.a.4.0.0.0.2.3.b
K|ELI Lilly And Company|U||c6|cd|jx|2g.y4m.p.j.8.2.1.0.b.6.4.4.9
K|Exxon Mobil Corporation|U||k4|8r|jx|2h.lzo.1b.v.0.4.0.0.5.j.0.0.j
K|National Parks Conservation Association|U||lc|d2|jx|2i.29v.76.3h.0.b.5.0.0.0.0.0.1
K|Consumer Technology Association|U||h9|em|jw|2j.ed0.3y.2n.0.1.7.4r.0.0.1.1.y
S|WinSenate|D|super pac ie only|h1|dj||6at0
S|Defend American Jobs|R|super pac ie only|ed|ey||2lnp.jag
S|NO Going Back PAC Inc.|R|super pac ie only|bc|ei||1ul9
S|Americans for Prosperity Action, Inc. (AFP Actio|R|hybrid pac nonqualified|do|ft||1rbv.azu0
S|Protect Progress|D|super pac ie only|8q|as||znt.jag
S|LCV Victory Fund|D|super pac ie only|ag|fm||xj7.t0as
S|United Democracy Project (UDP)|M|super pac ie only|8n|3u||rbg.hkps
S|WIN IT Back PAC|M|super pac ie only|a8|cv||r53
S|NRCC|R|party qualified|6v|f6||qcl
S|DCCC|D|party qualified|h8|ff||otl
S|Last Best Place PAC|D|super pac ie only|gn|gj||opo
S|Fairshake|M|super pac ie only|7g|cb||i4k.k1g8
S|NRSC|R|party qualified|9u|bn||gdi
S|Duty and Country|D|super pac ie only|ex|f9||flr
S|Lower Costs Now|D|super pac ie only|if|f2||eka
S|AB PAC|D|hybrid pac nonqualified|8r|fz||e68.a4nr
S|A Stronger Michigan|D|super pac ie only|4y|3k||d9n
S|North Star|D|super pac ie only|d2|g4||ceu
S|DSCC|D|party qualified|go|fx||cee
S|Nebraska Values PAC|D|super pac ie only|nu|dh||c8h
S|Your Community PAC|D|super pac ie only|dk|f8||c5a.3m0i
S|FIX Washington PAC|R|super pac ie only|2z|f0||c4w
S|People Over Politics Action Fund|D|super pac ie only|ll|gh||bd7
S|EDF Action Votes|D|super pac ie only|c3|dz||aha.cd7n
S|Safety & Affordability PAC Inc.|R|super pac ie only|9n|e5||afv
S|Club For Growth Action|M|super pac ie only|a0|e8||9vf.b4
S|New Deal for All, Inc.|D|super pac ie only|jp|g7||9gm
S|VoteVets|D|hybrid pac qualified|ce|f3||8an.n5c
S|Accountability Project Inc|R|super pac ie only|j2|39||89o
S|Equality PAC|D|hybrid pac|8k|ac||0.4pz
S|HMP|D|hybrid pac qualified|91|e7||4v5t.wo6y
S|National Association Of Realtors Congressional F|M|super PAC|7x|dk||0.9h1s
S|Communications Workers Of America - Working Voic|D|super PAC|7s|2o||0.6x8h
S|Everytown For GUN Safety Victory Fund (Everytown|D|super PAC|n5|ev||0.98er
S|Laborers' International Union Of North America P|D|super PAC|j8|2t||0.4ac4
S|Make America Great Again Inc.|R|super PAC|8t|f2||0.2oef
S|Maga Inc.|R|super PAC|cg|c1||0.2sb4
S|National Nurses United For Patient Protection|D|super PAC|33|cu||0.31vj
S|SLF PAC|R|super PAC|cz|cx||0.w08c
S|CLF|R|super PAC|9z|ab||0.wzre
S|NHA Action|U|super PAC|9y|ef||0.14ic
S|SMP|U|super PAC|95|ep||0.1px6
S|Neighbor Voices PAC|D|super PAC|5i|g0||0.uv4
S|AFL-CIO Committee On Political Education Treasur|D|super PAC|4h|fa||0.bxi
S|WAY To Lead PAC|D|super PAC|84|2n||0.l7w
S|GOA Victory Fund|R|super PAC|6r|3g||0.k28
S|Organizing Empowerment PAC|U|super PAC|5r|fk||0.hqw
S|Givegreen United Action|D|super PAC|6o|gu||0.k5i
S|FF PAC|D|super PAC|6w|gi||0.1nlso
S|Democracy PAC|U|super PAC|2m|id||0.nkrk
S|Working For Working Americans - Federal|U|super PAC|1h|it||0.a46e
S|Duty To America PAC|U|super PAC|od|iv||0.52eo
S|Climate Power Action|U|super PAC|4x|id||0.2868
S|Blackpac|U|super PAC|5o|hj||0.1r2u
S|FC PAC|U|super PAC|p0|iu||0.1czw
C|NRSC|R|party national committee|ij|ap||1nff.du
C|DSCC|D|party national committee|a3|9f||1ekb.hp
C|DCCC|D|party national committee|9f|9o||t5c.e4
C|NRCC|R|party national committee|hm|a7||gt8.8e
C|Harris Victory Fund|D|joint fundraising committee|4b|4i||b50.hx
C|Johnson Leadership Fund|R|joint fundraising committee|ik|ce||9u6.3t
C|McCarthy Victory Fund|R|joint fundraising committee|l5|9a||81m.3u
C|Trump 47 Committee, Inc.|R|joint fundraising committee|kr|4k||7n1.3l
C|Bhfs-E, PC PAC (Brownstein Hyatt Farber Schreck|M|corporate pac|f0|ap||6i0.2d
C|DNC Services Corp / Democratic National Committe|D|party national committee|3h|c2||5rm.9x
C|Akin Gump Strauss Hauer & Feld LLP Civic Action|M|nonconnected pac|cu|b9||42n.1s
C|Cooper Victory Fund|D|joint fundraising committee|3e|53||3xe.80
C|Emmer Majority Builders|R|joint fundraising committee|n4|8o||3wf.2z
C|Katherine Clark Majority Fund|D|joint fundraising committee|88|8p||3vj.4o
C|Holland & Knight Committee For Effective Governm|M|nonconnected pac|j0|a3||3nv.1r
C|Casey Keystone Victory Fund|D|joint fundraising committee|9k|em||3mg.7r
C|BGR PAC|R|nonconnected pac|gr|dn||3i1.1h
C|Collins Victory Committee|R|joint fundraising committee|kc|7m||3hg.6j
N|Future Forward USA Action|U|501(c)(4)|56|hg||kvbb
N|Democratic Governors Association|U|527 political org|eo|9i||8c08
N|Republican Governors Association|U|527 political org|e9|9h||6ra1
N|Fund For Policy Reform Inc|U|501(c)(4)|3k|hq||5tyc
N|FF PAC|U|grantee|3u|i6||5e24
N|House Majority Forward|U|501(c)(4)|6r|g2||58gy
N|Sixteen Thirty Fund|U|501(c)(4)|7t|gg||548n
N|Stand Together Chamber Of Commerce Inc|U|501(c)(6)|dn|hd||4rzo
N|America Votes|U|501(c)(4)|7b|gn||4mmq
N|Republican State Leadership Committee - RSLC|U|527 political org|f9|a1||3uai
N|ONE Nation|U|501(c)(4)|bp|ey||3myg
N|American Action Network Inc|U|501(c)(4)|4i|a7||3mvf
N|AB Foundation|U|501(c)(4)|73|ha||2usz
N|Americans for Prosperity|U|501(c)(4)|e1|ib||2ld4
N|Jobsohio|U|501(c)(4)|5p|k||2jlc
N|Open Society Action Fund Inc|U|501(c)(4)|5q|gq||2818
N|Republican Attorneys General Association|U|527 political org|cb|dd||203q
N|Democratic Attorneys General Association, Inc.|U|527 political org|cv|dc||1yhv
N|Democratic Legislative Campaign Committee|U|527 political org|9p|dp||1wmy
N|Building America's Future|U|501(c)(4)|om|iv||1rhi
N|Restoration Of America|U|501(c)(4)|89|iw||1ia6
N|Advocacy Action Fund Inc|U|501(c)(4)|67|hb||1e2x
N|Climate Power|U|501(c)(4)|5n|hs||18k9
N|Eastern Atlantic States Regional|U|501(c)(5)|1p|iu||155o
N|North Fund|U|501(c)(4)|98|fr||10lb
N|Global Impact Social Welfare Fund|U|501(c)(4)|a7|gb||zyf
N|American Federation Of State County|U|501(c)(5)|l|gk||z1m
N|HMP|U|grantee|4s|h2||tpg
N|LCV Victory Fund|U|grantee|64|h1||rs0
N|America Votes|U|grantee|3z|i4||qdq
N|Honda Development & Manufacturing Of America LLC|U|grantee|54|l||opt
N|Congressional Leadership Fund|U|grantee|30|a3||lfo
N|AB PAC|U|grantee|65|i5||khi
N|AFSCME Working|U|527 / political org|l|gs||igm
N|American Independent Media|U|501(c)(4)|5t|i3||i4s
N|The Cleveland Clinic Foundation|U|501(c)(3)|6b|k||hv1
N|Americans for Prosperity Action|U|grantee|dg|ib||hlc
N|America Votes Education Fund|U|501(c)(3)|48|i7||euq
N|National Philanthropic Trust|U|501(c)(3)|3r|i2||cxa
N|OUR American Future Action|U|grantee|44|hh||cmk
N|Working America Education Fund|U|501(c)(3)|41|i8||btk
N|American Majority Action Inc|U|501(c)(4)|8z|iw||b0t
N|Floridians Protecting Freedom|U|grantee|6g|hj||asw
N|Campaign for a Family Friendly Economy|U|501(c)(4)|5w|hm||ard
N|NAR Fund|U|527 / political org|6q|e2||ai2
N|Courier Newsroom Inc|U|grantee|4c|ia||ahq
N|Congressional Institute|U|Travel sponsor|l4|86||1
N|Center Forward|U|Travel sponsor|a8|6r||1
N|Conservative Partnership Institute|U|Travel sponsor|mn|fp||0
N|American Israel Education Foundation|U|Travel sponsor|cu|ds||0
N|Global Women's Innovation Network (GlobalWIN)|U|Travel sponsor|6k|71||0
N|Stanford University|U|Travel sponsor|gy|h1||0
N|Third Way Foundation, Inc.|U|Travel sponsor|3o|94||0
N|Republican Main Street Partnership|U|Travel sponsor|it|gh||0
N|Ripon Society and the Franklin Center for Global|U|Travel sponsor|nv|7s||0
N|Animal Wellness Action|U|501(c)(4)|28|5f||0
N|Ducks Unlimited Inc|U|501(c)(3)|ni|n||0
N|Energy Infrastructure Council|U|501(c)(6)|qr|8n||0
N|International Franchise Association|U|501(c)(6)|r3|3q||0
N|Community Oncology Alliance Inc|U|501(c)(6)|p|gf||0
N|National Committee To Preserve Social Security A|U|501(c)(4)|d8|is||0
N|Texas Farm Bureau|U|501(c)(5)|gl|is||0
N|Manufactured Housing Institute|U|501(c)(6)|q6|hx||0
N|Bipartisan Policy Center Action Inc|U|501(c)(4)|o|4b||0
N|Campaign For Sustainable RX Pricing|U|501(c)(6)|3l|3e||0
N|American Council Of Life Insurers|U|501(c)(6)|1w|bu||0
N|American Gaming Association|U|501(c)(6)|l0|hl||0
F|Embassy of the Republic of Korea|U|KOREA, SOUTH|hy|dm||eb.1
F|The Embassy of the Republic of Kazakhstan|U|KAZAKHSTAN|37|53||dp.1
F|Foreign Ministry of Azerbaijan|U|AZERBAIJAN|7k|1e||cd.1
F|Kurdistan Regional Government|U|IRAQ|lz|37||b1.1
F|Administrative Ministry of the Presidency, Domin|U|DOMINICAN REPUBLIC|4z|2l||ad.1
F|Embassy of the State of Qatar|U|QATAR|o5|d4||a4.1
F|Ministry of Justice of the Republic of Azebraija|U|AZERBAIJAN|6m|1h||9m.1
F|Embassy of the Kingdom of Bahrain to the United|U|BAHRAIN|r3|ck||8a.1
F|Okinawa Prefectural Government of Japan|U|JAPAN|2y|2s||6v.1
F|Embassy of the Republic of Cyprus in the United|U|CYPRUS|r1|d5||6u.1
F|Embassy of the Republic of Serbia|U|SERBIA|qz|dp||6q.1
F|Embassy of Mexico|U|MEXICO|fa|ir||6l.1
F|Turkish Republic of Northern Cyprus (TRNC) Washi|U|CYPRUS|r4|ew||5z.1
F|Ministry of Foreign Affairs of the Arab Republic|U|EGYPT|2u|5y||5q.1
F|Ministry of Foreign Affairs of the Kingdom of Sa|U|SAUDI ARABIA|3q|47||59.1
F|Embassy of Colombia|U|COLOMBIA|1q|9j||4u.1
F|Asociacion Colombiana de Ciudades Capitales|U|COLOMBIA|1p|ah||4u
F|The Government of the Republic of Benin|U|BENIN|45|gj||4s.1
F|Government of the Republic of Angola|U|ANGOLA|3t|g9||4s.1
F|Embassy of the United Arab Emirates|U|UNITED ARAB EMIRATES|9h|2y||4l.1
F|Commissariat of the Holy Land for the USA|U|ISRAEL|px|dg||4j
F|Qatar Foundation for Education, Science and Comm|U|QATAR|bn|hz||47
F|Embassy of India|U|INDIA|ps|gb||3i.1
R|Brownstein Hyatt Farber Schreck, LLP|U|FARA registrant|an|9d||ec
R|Friedlander Consulting Group LLC|U|FARA registrant|9q|39||ck
R|BGR Government Affairs, LLC|U|FARA registrant|mu|bw||ar
R|Vision Americas LLC|U|FARA registrant|9o|5t||ad
R|Kurdistan Regional Government - Liaison Office -|U|FARA registrant|fj|4e||92
R|Akin, Gump, Strauss, Hauer & Feld, LLP|U|FARA registrant|da|8i||82
R|LB International Solutions, LLC|U|FARA registrant|ne|cx||7f
R|Squire Patton Boggs, LLP|U|FARA registrant|bk|co||7b
R|Okinawa Prefecture DC Office, Inc.|U|FARA registrant|74|5b||6v
R|Mercury Public Affairs, LLC|U|FARA registrant|kr|d6||6u
R|Glassman Enterprises, LLC|U|FARA registrant|eb|ga||6k
R|Cornerstone Government Affairs|U|FARA registrant|e5|9p||6c
R|ArentFox Schiff LLP|U|FARA registrant|ih|7w||6c
R|Livingston Group, LLC|U|FARA registrant|j3|bc||59
R|Holland & Knight|U|FARA registrant|ju|ax||52
R|Dentons Global Advisors Government Relations LLC|U|FARA registrant|6h|ad||4y
R|Venable, LLP|U|FARA registrant|d3|ed||4a
A|White House and EOP|U|Executive agency|ck|8t||13t5
A|HHS|U|Executive agency|bi|av||yev
A|Defense|U|Executive agency|97|3y||m8f
A|Treasury|U|Executive agency|fk|8f||k3n
A|Transportation|U|Executive agency|h4|85||heq
A|Commerce|U|Executive agency|mq|88||f9t
A|EPA|U|Executive agency|ep|ae||bsg
A|USDA|U|Executive agency|9m|ex||br8
A|Energy|U|Executive agency|nz|6x||b4n
A|Homeland Security|U|Executive agency|ev|2u||9s1
A|USTR|U|Executive agency|5j|32||83j
A|State|U|Executive agency|m3|3l||7xb
A|Interior|U|Executive agency|mz|fc||7qk
A|Labor|U|Executive agency|6x|7v||5te
A|Education|U|Executive agency|bq|fu||4do
A|Justice|U|Executive agency|p3|dl||3gm
A|SEC|U|Executive agency|ot|gd||27h
A|SBA|U|Executive agency|29|7l||24j
H|Transportation and Infrastructure Committee|U|HSPW|eq|5e||1v
H|Appropriations Committee|U|HSAP|ek|5p||1r
H|Armed Services Committee|U|HSAS|da|4d||1l
H|Energy and Commerce Committee|U|HSIF|fk|97||1i
H|Agriculture Committee|U|HSAG|hg|db||1h
H|Financial Services Committee|U|HSBA|be|6v||1h
H|Foreign Affairs Committee|U|HSFA|c7|56||1h
H|Oversight and Government Reform Committee|U|HSGO|ay|6o||1b
H|Natural Resources Committee|U|HSII|lr|7i||19
H|Ways and Means Committee|U|HSWM|ez|8l||19
H|Judiciary Committee|U|HSJU|jn|ag||18
H|Science, Space, and Technology Committee|U|HSSY|9a|50||14
H|Budget Committee|U|HSBU|et|8o||11
H|Education and Workforce Committee|U|HSED|e6|42||11
H|Homeland Security Committee|U|HSHM|em|64||x
H|Appropriations Committee|U|SSAP|dr|5g||s
H|Senate Committee on Commerce, Science, and Trans|U|SSCM|dc|65||s
H|Intelligence (Permanent Select) Committee|U|HLIG|gc|3a||r
H|Armed Services Committee|U|SSAS|m0|5n||r
H|Senate Committee on Finance|U|SSFI|ma|5c||r
H|Small Business Committee|U|HSSM|hm|3u||q
H|Veterans' Affairs Committee|U|HSVR|aj|51||p
H|Senate Committee on Banking, Housing, and Urban|U|SSBK|kn|35||o
H|House Select Committee on the Strategic Competit|U|HSZS|l6|it||o
H|Senate Committee on Agriculture, Nutrition, and|U|SSAF|dr|4q||n
H|Senate Committee on Health, Education, Labor, an|U|SSHR|62|ez||n
H|Senate Committee on Foreign Relations|U|SSFR|ow|7e||m
H|Senate Committee on the Judiciary|U|SSJU|3y|81||l
H|Senate Select Committee on Intelligence|U|SLIN|g0|9r||l
H|Senate Committee on Energy and Natural Resources|U|SSEG|bi|5w||k
H|Senate Committee on the Budget|U|SSBU|3g|7p||k
H|Joint Economic Committee|U|JSEC|iw|fd||k
H|Senate Committee on Small Business and Entrepren|U|SSSB|d5|eo||j
H|Senate Committee on Veterans' Affairs|U|SSVA|d7|fq||j
H|Senate Committee on Environment and Public Works|U|SSEV|m5|73||i
H|Senate Committee on Rules and Administration|U|SSRA|3c|6n||h
H|Senate Committee on Homeland Security and Govern|U|SSGA|fh|4l||f
H|Rules Committee|U|HSRU|ga|4r||d
H|Senate Special Committee on Aging|U|SPAG|7c|3l||d
H|Committee on House Administration|U|HSHA|a6|5f||c
H|Senate Committee on Indian Affairs|U|SLIA|3n|de||b
H|Joint Committee on Printing|U|JSPR|4a|6q||a
H|Joint Committee on Taxation|U|JSTX|li|6p||a
H|Joint Committee of Congress on the Library|U|JSLC|48|6z||a
H|Commission on Security and Cooperation in Europe|U|JCSE|nf|cn||9
H|United States Senate Caucus on International Nar|U|SCNC|mv|d7||7
H|Senate Select Committee on Ethics|U|SLET|n8|br||6
W|An act to provide for reconciliation pursuant to|R|hr1-119|cz|70||21t.1
W|National Defense Authorization Act for Fiscal Ye|R|hr8800-119|fo|5i||ms
W|National Defense Authorization Act for Fiscal Ye|R|hr2670-118|fc|5v||m8.1
W|National Defense Authorization Act for Fiscal Ye|R|s2296-119|lf|5k||kh
W|National Defense Authorization Act for Fiscal Ye|R|s4784-119|jk|5n||jx
W|Full-Year Continuing Appropriations and Extensio|R|hr1968-119|fw|50||jw.1
W|Servicemember Quality of Life Improvement and Na|R|hr8070-118|g1|5h||is
W|Consolidated Appropriations Act, 2024|R|hr4366-118|lk|9t||hx.1
W|Streamlining Procurement for Effective Execution|R|hr3838-119|f5|67||hm
W|National Defense Authorization Act for Fiscal Ye|D|s2226-118|hz|4x||hi
W|Department of Defense Appropriations Act, 2026|R|hr4016-119|id|52||gu
W|Department of Defense Appropriations Act, 2025|R|hr8774-118|gw|4v||ft
W|Department of Defense Appropriations Act, 2027|R|hr9495-119|9w|b6||fp
W|National Defense Authorization Act for Fiscal Ye|D|s4638-118|i6|4g||fo
W|American Relief Act, 2025|R|hr10545-118|ge|60||ew.1
W|Department of Defense Appropriations Act, 2026|R|s2572-119|cw|4u||eo
W|Department of Defense Appropriations Act, 2024|R|hr4365-118|e4|4g||e0
W|Further Consolidated Appropriations Act, 2024|R|hr2882-118|g9|77||do.1
W|Establishing the congressional budget for the Un|R|hconres14-119|c8|5r||do
W|Department of Defense Appropriations Act, 2025|D|s4921-118|hc|47||cr
W|Tax Relief for American Families and Workers Act|R|hr7024-118|hj|5u||cg
W|Consolidated Appropriations Act, 2026|R|hr7148-119|gk|5j||bw.1
W|Department of Defense Appropriations Act, 2024|D|s2587-118|d9|3s||bv
W|Continuing Appropriations, Agriculture, Legislat|R|hr5371-119|iz|54||b7.1
W|Share the Savings with Seniors Act|R|hr5376-118|gi|cc||b3
W|Departments of Labor, Health and Human Services|R|hr9260-119|gj|46||an
W|Departments of Labor, Health and Human Services|R|s2587-119|is|61||ad
W|BUILD America 250 Act|R|hr8870-119|hr|49||a9
W|Departments of Labor, Health and Human Services|R|hr9029-118|en|4r||a6
W|Transportation, Housing and Urban Development, a|R|hr9028-118|iq|5s||a2
U|Congressional Equality Caucus|U|Caucus|5e|9e||4h
U|Republican Study Committee|U|Caucus|i4|dx||4a
U|Congressional Taiwan Caucus|U|Caucus|in|d0||3k
U|Congressional Black Caucus|U|Caucus|5w|7k||2n
U|Congressional Western Caucus|U|Caucus|h2|cs||2e
U|Congressional Asian Pacific American Caucus|U|Caucus|6d|c0||2c
U|Congressional Progressive Caucus|U|Caucus|68|9k||25
U|Climate Solutions Caucus|U|Caucus|di|df||1q
B|American Israel Public Affairs Committee|U|Form 3L bundler|86|c5||gix
B|J Street|U|Form 3L bundler|4k|fy||16l
B|Mortgage Bankers Association|U|Form 3L bundler|4o|8a||1q
B|League Of Conservation Voters|U|Form 3L bundler|44|il||10
B|National Association Of Broadcasters|U|Form 3L bundler|by|ec||x
M|Nicholas A. Langworthy|R|H-NY-23|||bk|37.2u4.9v.y.4u.0.3.0.0.7v.0.7.76.l.0.0.3.2.0.0.7t
M|Lucy McBath|D|H-GA-6|||bj|au.pj.3l.0.29.7k.0.5.2.1p.9.3.3n.l.1b.0.2.4.5.0.7u
M|Betty McCollum|D|H-MN-4|||bj|3s.2mt.99.0.36.f.0.5.2.r.8.5.ar.8.0.0.1.0.1k.0.7v
M|Barry Moore|R|H-AL-1|||bi|98.xe.5l.19.1o.d78.17c.1.2.1c.a.0.55.q.0.0.2.3.9.0.7w
M|Warren Davidson|R|H-OH-8|||bi|a3.s8.52.q.1t.3.0.5.2.3u.k.6.2n.9.2.0.2.4.0.0.7x
M|Josh Harder|D|H-CA-9|||bh|84.192.3h.0.2i.2b.12a.1.5.2k.7.1.26.2.2.0.1.2.0.0.7z
M|Brian Jack|R|H-GA-3|||be|2g.30q.8u.jy.6a.23y.1s.0.1.9.3.d.li.4.0.0.3.0.0.0.80
M|Scott Perry|R|H-PA-10|||be|ak.bb.3y.fr.s.2u4.a13.0.2.1m.k.8.z.h.0.0.4.3.0.0.81
M|Ron Estes|R|H-KS-4|||bb|66.1k1.cw.0.31.0.0.0.1.6p.f.4.41.h.0.0.3.2.f.0.83
M|Ami Bera|D|H-CA-6|||ba|7z.16x.6n.0.2l.n.0.0.7.13.y.b.84.u.1.0.2.5.r.0.84
M|Robert P. Bresnahan, Jr.|R|H-PA-8|||b9|7h.pr.93.iw.22.1ed.e23.1.0.11.5.1.i.4.1u.2n.3.1.4.0.85
M|Madeleine Dean|D|H-PA-4|||b7|95.wy.7m.0.26.0.0.6.4.28.c.i.25.g.0.0.2.2.1y.0.86
M|Lauren Underwood|D|H-IL-14|||b7|93.12l.22.1.34.4h.0.3.3.4q.9.4.6u.5.0.0.1.3.0.0.87
M|Gabe Vasquez|D|H-NM-2|||b7|5j.1tn.9w.0.5z.pm.3gl.0.0.1b.a.7.20.2.0.0.2.2.6.0.88
M|Hillary J. Scholten|D|H-MI-3|||b7|7l.18a.89.4.4v.be.hv.1.1.38.7.3.3u.9.0.0.2.1.3.0.89
M|Janice D. Schakowsky|D|H-IL-9|||b6|bh.lw.2s.0.1q.0.0.9.5.56.c.2.1t.m.0.0.1.4.0.0.8a
M|Jason Crow|D|H-CO-6|||b6|9e.109.1e.16.1o.b.0.3.5.28.i.d.42.k.0.0.2.1.t.0.8b
M|Aaron Bean|R|H-FL-4|||b6|3f.2n7.dm.5.6a.0.0.1.0.26.9.3.5y.d.2.0.1.2.a.0.8c
M|Scott Franklin|R|H-FL-18|||b5|83.17w.4s.0.2b.0.0.6.1.1c.a.3.6h.p.i.2f.2.2.1t.0.8d
M|Nicholas J. Begich III|R|H-AK-0|||b5|9d.q5.81.4o.1x.2zs.dui.1.2.2l.0.4.k.2.5.0.3.2.4.0.8e
M|James P. McGovern|D|H-MA-2|||b3|79.1he.2n.0.2j.0.0.4.2.2p.d.6.30.a.0.0.2.2.0.0.8g
M|Jamie Raskin|D|H-MD-8|||b3|9q.v1.4f.n.2u.4.0.5.8.1y.d.5.3u.b.2.0.1.4.0.0.8h
M|Kristen McDonald Rivet|D|H-MI-8|||b3|5k.1v6.7t.b.6k.14c.15p.0.2.1u.3.1.1m.a.0.0.2.1.0.0.8i
M|Sean Casten|D|H-IL-6|||b2|ag.oq.6j.0.1l.25.0.5.7.3k.7.2.a.w.0.0.2.1.0.0.8k
M|Tina Smith|D|S-MN|||ax|8s.14c.24.0.1j.0.0.4.2.5i.6.c.i.0.5.8.4.0.0.0.8m
M|Emilia Strong Sykes|D|H-OH-13|||ax|6r.1eb.a2.3.58.1wi.1g2.1.2.1o.3.1.3f.a.0.0.2.3.0.0.8n
M|Salud O. Carbajal|D|H-CA-24|||aw|af.p1.6r.0.1j.15.0.1.7.2v.f.6.3j.x.0.0.3.7.v.0.8o
M|James A. Himes|D|H-CT-4|||au|8x.uu.ak.0.2b.0.0.7.6.f.e.8.23.u.2.1.2.4.14.0.8p
M|Derrick Van Orden|R|H-WI-3|||at|9c.m9.9y.75.1m.20l.f9j.0.2.2o.7.3.32.6.0.0.3.0.i.0.8q
M|Grace Meng|D|H-NY-6|||at|av.ox.46.0.1w.0.0.6.5.1s.g.9.1t.h.5.0.1.4.0.0.8r
M|Ryan Mackenzie|R|H-PA-7|||at|7n.rv.6p.i2.24.102.ezl.0.0.1b.d.0.1o.5.0.0.3.0.0.0.8s
M|Jared F. Golden|D|H-ME-2|||ar|9t.ux.4d.d.2l.130.4yh.0.2.1x.c.8.50.6.0.0.2.1.0.0.8t
M|Lois Frankel|D|H-FL-22|||aq|cu.bt.3g.0.14.5e.2y.4.2.11.o.7.1g.f.1x.3y.1.4.2.0.8u
`;
const RSD = `
M|John B. Larson|D|H-CT-1|||an|78.1be.8v.0.2x.1e.45.3.6.z.9.2.4r.4.1.0.1.4.5.0.8v
M|Robert Garcia|D|H-CA-42|||ae|5q.1vs.4y.q.4t.8l.0.0.0.1b.a.0.6e.k.1.0.2.2.0.0.8w
M|Randy K. Weber, Sr.|R|H-TX-14|||ae|an.ok.5p.0.1m.2.0.1.8.45.c.4.3a.v.0.0.2.3.e.0.8x
M|Andrea Salinas|D|H-OR-6|||ad|4g.2ce.93.0.7b.v.q.0.2.27.4.2.6m.i.0.0.2.3.6.0.8y
M|Mike Quigley|D|H-IL-5|||ac|a8.sa.53.0.1x.0.0.8.8.17.g.7.1t.i.0.0.2.1.9.0.8z
M|Suzanne Bonamici|D|H-OR-1|||ab|ad.s9.3l.0.1f.b.0.8.3.56.3.5.1e.2.2.0.2.4.0.0.90
M|Christopher H. Smith|R|H-NJ-4|||aa|d2.co.1g.6.10.3n.0.6.4.2p.w.0.6m.2.0.0.1.3.0.0.91
M|Brittany Pettersen|D|H-CO-7|||a9|6c.1ie.af.0.5t.2s.0.1.2.2b.5.3.2o.a.1.0.1.1.0.0.92
M|Chip Roy|R|H-TX-21|||a9|9l.x1.1v.2k.1r.c.0.1.5.47.8.3.8d.g.2.1.3.1.0.0.93
M|Michelle Fischbach|R|H-MN-7|||a8|7k.15l.ai.n.2w.4m.0.1.2.29.5.5.2k.k.0.0.2.2.l.0.94
M|Paul Tonko|D|H-NY-20|||a7|ah.mp.8h.0.25.0.0.6.3.3n.9.3.23.m.0.0.2.3.0.0.95
M|Jake Auchincloss|D|H-MA-4|||a7|9j.u4.73.j.2k.5o.0.1.3.24.a.5.1j.k.0.0.1.2.1.0.96
M|Eric A. "Rick" Crawford|R|H-AR-1|||a7|75.1di.89.0.2k.0.0.2.2.2z.d.3.4g.7.0.0.3.2.j.0.97
M|Brian Babin|R|H-TX-36|||a6|8w.vq.7p.29.2a.d.0.1.4.2j.7.6.2q.e.7.2.2.4.1f.0.98
M|Daniel S. Goldman|D|H-NY-10|||a4|aj.s6.23.s.2h.7z.31.0.2.20.d.1.6m.8.5d.a5.2.3.0.0.99
M|Richard McCormick|R|H-GA-7|||a4|a0.v4.3e.4.20.67.0.0.1.1h.k.e.2n.j.6.d.3.2.t.0.9a
M|Craig A. Goldman|R|H-TX-12|||a4|71.1bu.7h.2p.3f.11k.18.0.1.23.6.0.s.b.0.0.1.0.j.0.9b
M|Elizabeth Warren|D|S-MA|||a3|ex.h.0.0.5.0.bc.5.8.6a.8.b.x.0.0.0.4.0.0.0.9c
M|Julie Johnson|D|H-TX-32|||a3|8t.14a.1w.0.34.1ub.4m.0.0.1c.9.0.48.7.4c.23.4.0.9.0.9d
M|Jake Ellzey|R|H-TX-6|||a3|3w.2e0.c7.4n.4d.3r.0.0.0.3.d.3.9z.f.0.0.2.2.10.0.9e
M|Julie Fedorchak|R|H-ND-0|||a1|7a.17m.ak.16.37.8g.g6.0.2.1x.5.3.k.a.0.0.1.2.0.0.9g
M|Gary J. Palmer|R|H-AL-6|||a0|at.mw.68.0.1q.3n.0.0.2.3g.e.6.2g.k.2.0.2.2.l.0.9h
M|Christopher R. Deluzio|D|H-PA-17|||a0|9v.uf.4z.4.2h.87.1g.0.2.5c.7.8.4r.7.0.0.2.1.0.0.9i
M|Jasmine Crockett|D|H-TX-30|||9z|ar.pb.4i.0.2o.rw.3gc.2.3.16.a.5.u.6.0.0.3.2.0.0.9j
M|Peter Welch|D|S-VT|||9z|be.op.d.0.1l.0.0.4.5.8a.b.5.20.0.1.0.4.2.a.0.9k
M|Shomari Figures|D|H-AL-2|||9z|6y.1fr.6t.5.4j.5bf.2j4.1.1.v.3.4.30.3.0.0.2.1.0.0.9l
M|Derek Tran|D|H-CA-45|||9x|7r.18c.6s.9.41.3wm.bo.0.2.h.6.5.50.4.6.0.2.2.0.0.9n
M|Judy Chu|D|H-CA-28|||9x|b4.na.32.0.1b.0.0.4.6.3v.b.6.19.4.2.0.2.4.3.0.9o
M|Sam T. Liccardo|D|H-CA-16|||9x|7m.1ai.5l.j.3r.1fa.9v.0.0.1c.7.1.3h.9.4.0.1.3.0.0.9p
M|Sharice Davids|D|H-KS-3|||9w|64.1oe.8z.0.5s.5r.0.1.1.1m.6.4.1j.8.0.0.2.0.4.0.9q
M|Dale W. Strong|R|H-AL-5|||9u|4f.2dp.8k.8.4r.0.0.2.0.13.d.5.6a.5.0.0.2.1.8.0.9r
M|Nanette Diaz Barragán|D|H-CA-44|||9s|69.1m4.9m.0.3g.0.0.2.6.22.4.5.8u.9.0.0.1.5.z.0.9s
M|Eugene Simon Vindman|D|H-VA-7|||9s|8g.15e.42.4.4e.1wv.1e2.0.0.1r.9.2.7k.7.0.0.2.1.0.0.9t
M|Val T. Hoyle|D|H-OR-4|||9r|7g.1bz.61.0.2t.8m.oq.0.1.1n.0.8.c.0.w.1e.2.1.0.0.9u
M|Maxine Waters|D|H-CA-43|||9n|a4.tx.40.0.1q.0.0.5.4.2f.9.4.2g.g.0.0.1.4.0.0.9x
M|Pat Harrigan|R|H-NC-10|||9j|8b.15n.4f.b.2n.oa.8.0.0.1h.9.3.2i.d.1.0.2.0.0.0.9y
M|Jeff Hurd|R|H-CO-3|||9g|80.15s.6l.z.3a.1z4.21g.0.0.12.6.2.2l.i.0.0.3.2.d.0.a0
M|Tom Barrett|R|H-MI-7|||9g|9a.od.91.6f.22.29x.lgg.1.0.1i.5.1.k.4.0.0.2.0.0.0.a1
M|Marc A. Veasey|D|H-TX-33|||9g|88.10u.ag.0.2k.0.0.3.3.i.l.c.8e.h.0.0.1.5.8.0.a2
M|Kevin Kiley|I|H-CA-3|||9e|b1.l6.5l.15.1k.1tn.2lv.0.0.3w.7.2.1j.8.0.0.3.4.0.0.a4
M|Brad Knott|R|H-NC-13|||9b|5u.1rd.8m.j.4r.5l.a5.1.0.f.8.1.2g.8.0.0.4.0.0.0.a6
M|Ron Johnson|R|S-WI|||9a|eg.41.k.0.c.2e.0.b.4.2a.f.6.s.0.1.0.4.0.0.0.a7
M|Cory Mills|R|H-FL-7|||9a|9u.y6.1c.4.1r.0.b6.0.0.m.t.c.5u.w.0.0.2.1.0.0.a8
M|Laura Gillen|D|H-NY-4|||9a|9n.x1.3k.1.3l.3zw.1pv.0.0.3t.3.1.2g.2.0.0.2.1.9.0.a9
M|Randy Fine|R|H-FL-6|||96|9f.xz.1y.2t.25.2v0.26.0.0.1q.7.0.92.5.4.0.2.0.6.0.aa
M|Pat Fallon|R|H-TX-4|||94|cp.dq.2m.0.14.0.0.3.2.2e.n.7.0.a.b.0.3.4.9.0.ab
M|Michael Baumgartner|R|H-WA-5|||94|bl.kc.3i.0.1f.3k.ic.0.1.3u.d.1.a.8.0.0.3.1.8.0.ac
M|Lance Gooden|R|H-TX-5|||94|b6.jp.46.2c.1c.0.0.0.2.47.k.5.4g.e.3.0.2.2.0.0.ad
M|Dave Min|D|H-CA-47|||8z|8p.14i.2q.0.2m.2q7.68f.0.0.q.5.0.4e.6.3.0.3.2.0.0.ae
M|John Garamendi|D|H-CA-8|||8y|by.h2.3b.0.1b.0.0.3.4.2f.m.8.2g.7.1.0.2.2.b.0.af
M|Ro Khanna|D|H-CA-17|||8v|dm.ag.1.0.g.31.12.1.4.2g.j.a.14.h.0.0.3.5.5.0.ah
M|Clay Higgins|R|H-LA-3|||8u|d1.9a.15.3w.a.0.0.5.2.3h.f.2.0.j.0.0.3.2.0.0.ai
M|Sarah McBride|D|H-DE-0|||8t|7s.1bb.3u.0.3f.c1.0.0.0.t.a.3.6y.e.0.0.2.0.0.0.aj
M|Chuck Edwards|R|H-NC-11|||8r|b2.n4.4k.5.21.i.o2.1.1.1m.6.3.2u.m.1.0.2.2.d.0.ak
M|Troy E. Nehls|R|H-TX-22|||8r|am.qo.3s.0.21.1g.0.3.3.3h.8.0.24.6.0.0.3.2.g.0.al
M|Jeff Crank|R|H-CO-5|||8n|7y.185.54.r.3o.1l0.1xy.0.1.c.8.2.1m.6.0.0.2.1.0.0.an
M|Wesley Bell|D|H-MO-1|||8n|9g.z7.3d.0.3b.4lp.jj.0.2.n.5.4.1c.b.0.0.3.3.0.0.ao
M|Pramila Jayapal|D|H-WA-7|||8m|eb.5i.h.0.o.1.0.6.6.3n.a.7.0.d.1.1.3.2.0.0.ap
M|John J. McGuire III|R|H-VA-5|||8m|aq.px.1a.2p.21.25k.2nh.0.0.u.8.3.3s.8.6.3.2.0.0.0.ar
M|Ed Case|D|H-HI-1|||8l|89.15b.5z.0.26.0.0.0.1.14.h.a.60.e.5.0.1.4.p.0.at
M|Maggie Goodlander|D|H-NH-2|||8l|7x.15s.2m.5o.36.tm.2v.1.0.8.8.4.6d.6.0.0.3.0.0.0.au
M|Bernard Sanders|I|S-VT|||8k|ey.c.1.0.6.0.0.9.e.dl.7.3.0.0.0.0.5.1.0.0.av
M|Michael F. Bennet|D|S-CO|||8k|e4.5e.e.18.e.0.0.a.6.6z.8.3.1m.0.0.0.4.1.4.0.aw
M|Bennie G. Thompson|D|H-MS-2|||8j|8a.116.9l.0.2f.0.0.5.2.s.6.0.7q.f.2.0.1.4.0.0.ax
M|Sarah Elfreth|D|H-MD-3|||8i|81.1aa.2t.0.3q.3e5.0.0.0.j.6.5.37.6.0.0.2.1.4.0.ay
M|Jared Huffman|D|H-CA-2|||8i|b7.ne.2q.0.1d.0.0.4.1.3u.5.5.1n.i.1.0.2.2.0.0.az
M|George Whitesides|D|H-CA-27|||8h|as.ny.54.6.1o.39j.1vn.1.0.19.3.4.y.2.7.7.2.1.0.0.b0
M|Michael Guest|R|H-MS-3|||8e|7p.1c1.4f.0.2l.0.0.1.3.b.5.6.5z.l.r.10.3.2.2.0.b1
M|Thomas Massie|R|H-KY-4|||8e|cx.d4.1q.0.y.31z.82l.0.5.1q.5.3.f.1.1.0.2.1.0.0.b2
M|Jennifer L. McClellan|D|H-VA-4|||8c|9p.u1.65.0.2f.u.0.1.0.1p.7.8.4m.u.1.2.1.2.0.0.b3
M|Wesley Hunt|R|H-TX-38|||8c|bx.fk.29.2k.17.pz.a24.0.1.10.8.3.u.8.2.0.2.0.0.0.b4
M|Josh Riley|D|H-NY-19|||8c|92.10z.3r.1.3k.48e.2hp.0.2.n.4.4.5q.3.0.0.2.1.0.0.b5
M|Riley M. Moore|R|H-WV-2|||8b|9i.wg.4q.x.2h.xc.0.0.1.y.a.0.a.3.2.0.1.0.7.0.b6
M|Joe Courtney|D|H-CT-2|||84|bs.hw.46.0.1n.0.0.3.4.2b.d.4.k.8.0.0.2.1.m.0.b7
M|Joe Wilson|R|H-SC-2|||83|c5.fm.3h.0.14.0.0.3.3.1a.1a.0.9o.d.0.0.3.2.2h.0.b8
M|Mark Takano|D|H-CA-39|||81|d4.bf.2j.0.19.3x.0.1.4.24.b.1.3a.g.1.0.2.4.1i.0.b9
M|Michael A. Rulli|R|H-OH-6|||80|87.13p.6y.o.3g.12.40.0.0.1a.2.0.1o.8.k.7.2.1.0.0.ba
M|Glenn Grothman|R|H-WI-6|||80|cj.e1.32.0.14.4.b.5.1.3i.6.2.1q.8.1.0.4.4.0.0.bb
M|Nydia M. Velázquez|D|H-NY-7|||7y|dl.9t.r.0.u.0.0.8.5.2l.8.5.k.7.0.0.2.5.0.0.bc
M|Mary Gay Scanlon|D|H-PA-5|||7y|cn.bx.4v.0.14.1.0.1.6.3z.7.3.1l.9.4.2.2.2.0.0.bd
M|Julia Brownley|D|H-CA-26|||7x|cq.df.2w.0.q.6q.0.1.5.31.5.3.a.6.1.0.3.1.0.0.be
M|Elijah Crane|R|H-AZ-2|||7x|e6.46.h.1u.7.39t.2ko.0.4.x.a.2.0.j.0.0.2.1.0.0.bf
M|Jefferson Van Drew|R|H-NJ-2|||7w|di.8s.27.6.p.di.159.1.4.2t.2.b.21.1.0.0.2.2.0.0.bh
M|Lizzie Fletcher|D|H-TX-7|||7w|9m.rc.8g.15.29.o.0.0.2.19.a.f.1c.d.0.0.1.1.0.0.bi
M|Mike Haridopolos|R|H-FL-8|||7w|72.1ds.50.38.2g.q2.0.0.0.6.6.3.ci.5.0.0.2.0.4.0.bj
M|Jonathan L. Jackson|D|H-IL-1|||7v|cf.g7.1o.0.1h.46.0.0.3.6.j.0.2s.f.w.1z.2.1.7.0.bk
M|James R. Walkinshaw|D|H-VA-11|||7u|6z.1ip.3v.0.3y.s5.3.0.0.k.2.5.3a.4.0.0.2.3.0.0.bl
M|Andrew Ogles|R|H-TN-5|||7u|do.81.1w.0.p.ni.0.0.1.2f.a.2.f.q.0.0.2.4.b.0.bm
M|Shri Thanedar|D|H-MI-13|||7r|ed.4b.r.0.l.272.cv.2.1.w.9.4.5.2.g.o.2.3.0.0.bn
M|J. Luis Correa|D|H-CA-46|||7q|ay.iq.9t.1.1l.2z.0.1.5.17.2.g.p.a.0.0.2.4.a.0.bo
M|Robert F. Onder, Jr.|R|H-MO-3|||7p|dv.5u.2f.0.o.1b4.1wl.0.2.2d.4.1.f.7.6.0.3.1.5.0.bp
M|Mark B. Messmer|R|H-IN-8|||7n|9w.on.4g.6c.1u.1hr.26.0.0.z.7.5.a.6.0.0.3.2.0.0.bq
M|Andrew S. Clyde|R|H-GA-9|||7n|de.bf.t.0.b.10.18.2.3.23.8.3.19.n.1.0.2.1.h.0.br
M|Gwen Moore|D|H-WI-4|||7n|86.158.6c.0.2n.s.0.1.2.1i.8.0.14.3.0.0.2.4.a.0.bs
M|Tim Moore|R|H-NC-14|||7n|ap.lc.4l.41.1h.m5.0.1.0.n.7.0.w.4.l.a.2.1.c.0.bt
M|Mike Ezell|R|H-MS-4|||7m|85.16u.5m.1.2u.24.0.0.0.25.8.3.2u.2.0.0.2.1.5.0.bu
M|Sylvia R. Garcia|D|H-TX-29|||7k|c8.dm.55.0.w.fi.0.1.2.1y.8.0.3b.7.0.0.2.3.0.0.bv
M|William R. Keating|D|H-MA-9|||7k|bm.m4.1g.0.1b.0.0.2.2.o.n.c.3t.1.p.g.2.2.1.0.bw
M|Bonnie Watson Coleman|D|H-NJ-12|||7g|ce.fe.2i.0.y.0.0.3.8.2a.4.9.1b.9.0.0.2.6.0.0.bx
M|Stephen F. Lynch|D|H-MA-8|||7f|dt.6m.22.0.v.26.5y.5.3.l.8.3.1l.6.3.0.2.3.0.0.bz
M|Victoria Spartz|R|H-IN-5|||7c|e8.5s.i.0.8.87.357.3.6.g.6.4.z.5.0.0.1.1.n.0.c1
M|Summer L. Lee|D|H-PA-12|||7b|dw.7m.h.0.h.lz.0.1.1.49.4.0.0.8.0.0.2.2.0.0.c2
M|Anna Paulina Luna|R|H-FL-13|||7a|e0.3w.n.2z.a.o9.4pj.0.2.x.b.3.0.c.0.0.2.3.7.0.c3
M|Frank J. Mrvan|D|H-IN-1|||79|6x.1a4.cn.0.3x.4u.0.0.2.9.6.3.37.1.0.0.1.1.0.0.c4
M|André Carson|D|H-IN-7|||78|bd.ja.61.0.14.0.0.2.6.o.b.4.0.l.0.0.3.5.0.0.c5
M|Deborah K. Ross|D|H-NC-2|||77|c4.ba.80.0.s.1.0.1.4.1x.7.4.k.9.d.5.3.2.0.0.c6
M|Paul A. Gosar|R|H-AZ-9|||77|ee.4s.5.0.9.0.0.5.6.2d.9.2.a.f.0.0.2.5.7.0.c7
M|James C. Justice|R|S-WV|||72|ax.lm.55.1u.1p.2wg.1mi.0.0.1h.3.3.3m.0.0.0.4.0.0.0.c8
M|Ilhan Omar|D|H-MN-5|||71|ej.32.c.0.d.kp.1v.1.3.r.b.a.q.b.0.0.2.4.a.0.c9
M|Norma J. Torres|D|H-CA-35|||70|c0.h3.2v.0.1l.0.0.4.3.1m.a.0.28.7.1.0.2.3.1j.0.ca
M|Emily Randall|D|H-WA-6|||70|bq.l4.1x.0.1n.22i.0.1.0.q.4.2.1k.b.1.1.2.1.1.0.cb
M|Jahana Hayes|D|H-CT-5|||6y|cd.dt.4d.0.29.cp.3q.1.2.1s.5.3.2e.4.0.0.2.4.0.0.cc
M|Nancy Pelosi|D|H-CA-11|||6x|dk.79.j.2s.n.0.0.h.a.1.8.3.28.0.l.w.0.3.25.0.ce
M|Suhas Subramanyam|D|H-VA-10|||6w|aa.up.21.0.38.ne.0.0.0.14.5.1.15.a.0.0.3.2.2.0.cf
M|Troy Downing|R|H-MT-2|||6w|bp.ij.4c.7.1e.ob.0.0.1.1o.5.1.p.c.0.0.2.1.0.0.cg
M|Timothy M. Kennedy|D|H-NY-26|||6v|9o.wf.3v.2.2j.1x.0.1.0.1f.9.1.23.3.1.0.2.2.5.0.ch
M|John W. Rose|R|H-TN-6|||6v|el.25.p.0.7.0.0.4.5.1y.9.2.1.9.4.0.2.2.0.0.ci
M|Morgan McGarvey|D|H-KY-3|||6u|8o.11b.60.0.2i.3.0.0.1.1l.3.3.1w.e.3.6.3.1.1i.0.cj
M|Joaquin Castro|D|H-TX-20|||6u|bo.m4.11.0.1h.0.0.1.3.10.o.g.51.6.0.0.2.3.c.0.ck
M|Henry C. "Hank" Johnson, Jr.|D|H-GA-4|||6u|co.c7.47.0.1d.0.0.1.6.1u.b.0.1q.h.0.0.2.6.9.0.cl
M|Alma S. Adams|D|H-NC-12|||6r|df.96.2n.0.j.0.0.6.a.1g.8.3.15.5.0.0.2.4.0.0.cm
M|John Fetterman|D|S-PA|||6q|dq.8f.d.r.o.1m.0.2.0.2z.5.7.w.0.c.8.4.0.0.0.cn
M|Maxine Dexter|D|H-OR-3|||6q|ae.u4.1p.0.1p.1ph.2.0.0.q.4.1.b.9.0.0.2.0.0.0.co
M|Morgan Luttrell|R|H-TX-8|||6p|bb.jn.2a.3l.1f.7.0.1.1.s.d.8.5.h.0.0.3.1.0.0.cp
M|Tracey Mann|R|H-KS-1|||6n|a1.r3.73.d.1n.0.0.0.1.2y.7.4.p.b.0.0.2.2.0.0.cq
M|Lauren Boebert|R|H-CO-4|||6n|cw.e1.r.8.o.mz.1fc.0.3.1m.4.3.k.1.0.0.2.6.0.0.cr
M|Jill N. Tokuda|D|H-HI-2|||6k|c2.ii.12.0.18.0.0.0.2.1p.e.7.z.k.0.0.3.3.16.0.cs
M|Johnny Olszewski, Jr.|D|H-MD-2|||6h|br.jz.2c.0.1m.5w.0.1.0.j.a.3.z.b.1.0.2.1.3.0.ct
M|Sara Jacobs|D|H-CA-51|||6h|ds.8a.g.1.u.0.0.0.0.1x.s.6.12.k.2.0.2.3.9.0.cu
M|Mark Pocan|D|H-WI-2|||6c|d6.bx.1e.0.16.0.0.5.4.10.a.2.l.9.0.0.2.3.0.0.cv
M|Brandon Gill|R|H-TX-26|||6b|bu.hy.2x.k.1i.pq.r0.0.1.15.3.0.14.a.0.0.3.0.0.0.cw
M|Tony Wied|R|H-WI-8|||6b|bc.kr.4i.6.1a.4.ja.1.0.p.4.0.p.2.4.0.3.1.0.0.cx
M|Seth Magaziner|D|H-RI-2|||68|b8.lc.4r.0.1y.1.0.1.1.22.8.2.16.3.2.1.2.1.0.0.cz
M|Valerie P. Foushee|D|H-NC-4|||67|dc.98.3a.0.t.1u8.6q.0.0.1j.5.3.z.a.0.0.2.3.5.0.d0
M|Jerrold Nadler|D|H-NY-12|||63|ca.f6.3b.0.z.0.0.2.8.1f.4.8.1j.5.0.0.2.3.0.0.d1
M|Shontel M. Brown|D|H-OH-11|||62|8u.zs.6c.0.2b.4.0.1.1.z.6.2.16.5.0.0.3.2.0.0.d2
M|Sydney Kamlager-Dove|D|H-CA-37|||62|ai.qb.4t.0.2j.0.0.1.0.1v.3.4.n.q.0.0.2.3.f.0.d3
M|Stacey E. Plaskett|D|H-VI-0|||61|9s.wz.2y.0.1o.0.0.1.3.s.6.6.2m.8.0.0.3.4.1g.0.d4
M|Keith Self|R|H-TX-3|||61|d8.cj.k.0.z.0.0.0.1.1f.o.c.12.o.0.0.3.1.1a.0.d5
M|Nellie Pou|D|H-NJ-9|||60|8j.13w.57.0.4h.2k.4c.0.0.g.5.2.5f.1.0.0.2.2.1.0.d6
M|April McClain Delaney|D|H-MD-6|||5z|bk.kw.2w.4.1e.f9.6g.0.0.v.1.1.u.2.8.l.2.2.0.0.d7
M|Addison P. McDowell|R|H-NC-6|||5y|8h.13s.4w.r.28.5h.0.0.0.f.4.0.46.6.0.0.3.0.0.0.d8
M|Cleo Fields|D|H-LA-6|||5y|cm.gg.e.0.p.8c.0.2.1.6.4.1.1j.5.a.1a.1.1.0.0.d9
M|Al Green|D|H-TX-9|||5x|ek.30.8.0.6.0.1b.5.3.r.d.2.0.1.0.0.2.4.0.0.db
M|Melanie A. Stansbury|D|H-NM-1|||5x|ck.ft.18.0.1o.1f.0.1.5.1c.5.3.2.8.0.0.2.2.8.0.dc
M|John W. Mannion|D|H-NY-22|||5w|bf.l6.3q.4.1y.2hz.12x.0.1.g.4.1.1r.0.0.0.2.1.0.0.dd
M|Jefferson Shreve|R|H-IN-6|||5w|dh.7m.3k.4.n.2j.0.0.0.v.9.1.a.n.y.1r.1.0.f.0.de
M|Sheri Biggs|R|H-SC-3|||5s|cs.b7.2z.1j.11.a0.0.0.1.u.9.0.2a.4.5.3.3.0.5.0.dg
M|Veronica Escobar|D|H-TX-16|||5p|ab.sw.3o.0.25.0.0.0.1.y.b.9.30.7.0.0.2.3.6.0.dh
M|Derek Schmidt|R|H-KS-2|||5p|aw.o1.4t.0.1s.99.24.0.0.d.7.3.0.7.0.0.3.0.0.0.di
M|Juan Vargas|D|H-CA-52|||5p|dg.9a.2k.0.l.0.0.4.2.n.e.3.1u.7.0.0.1.5.1.0.dj
M|Maxwell Frost|D|H-FL-10|||5o|bw.je.15.0.22.d.0.0.3.1h.5.2.3r.k.0.0.2.3.0.0.dk
M|Delia C. Ramirez|D|H-IL-3|||5o|bv.ju.14.9.r.0.0.1.1.1l.7.2.0.p.0.0.2.2.7.0.dl
M|Dwight Evans|D|H-PA-3|||5n|cz.cd.28.0.t.j.0.1.2.q.8.4.a.2.m.g.1.3.0.0.dm
M|Eric Burlison|R|H-MO-7|||5m|c6.f6.3m.7.1h.c.0.0.1.2e.4.1.1e.q.0.0.2.1.0.0.dn
M|Mark DeSaulnier|D|H-CA-10|||5l|ch.gl.q.0.l.0.0.5.2.1c.5.2.0.0.1.0.3.3.b.0.dp
M|Becca Balint|D|H-VT-0|||5l|bj.lt.24.0.1r.4d.0.0.3.z.6.2.1o.3.0.0.2.0.6.0.dq
M|Daniel Webster|R|H-FL-11|||5k|cb.fa.2y.a.18.d.0.2.3.i.6.2.u.l.0.0.3.1.0.0.dr
M|Tim Burchett|R|H-TN-2|||5j|eh.1y.1e.k.5.0.0.1.1.1n.n.8.19.a.0.0.3.1.0.0.ds
M|Teresa Leger Fernandez|D|H-NM-3|||5i|c1.gi.38.0.18.p.0.0.0.2c.4.2.12.c.1.0.2.3.e.0.dt
M|Tom McClintock|R|H-CA-5|||5h|dx.6q.14.0.x.0.0.4.4.1s.6.3.u.5.0.0.3.4.0.0.du
M|Alexandria Ocasio-Cortez|D|H-NY-14|||5g|eu.p.1.0.c.2.fe.1.2.22.1.1.1.6.0.0.1.3.0.0.dv
M|Matt Van Epps|R|H-TN-7|||5f|bz.gq.3g.0.18.1uk.19m.0.0.k.0.0.1c.0.1.1.2.1.0.0.dw
M|Yassamin Ansari|D|H-AZ-3|||5d|d5.ci.w.0.12.206.39.0.0.1c.2.5.f.1.0.0.2.2.1.0.dx
M|Kevin Mullin|D|H-CA-15|||5d|b0.n9.4p.0.29.0.0.0.3.11.7.3.19.e.0.0.1.4.0.0.dy
M|Chellie Pingree|D|H-ME-1|||58|e9.4a.1q.0.d.0.0.1.1.2w.9.2.5.d.0.0.2.1.0.0.e0
M|Mary E. Miller|R|H-IL-15|||55|ec.4b.u.0.c.l.2.2.0.1x.5.0.u.m.0.0.4.1.5.0.e1
M|Adelita S. Grijalva|D|H-AZ-7|||52|bi.nk.m.0.1d.if.5g.0.0.m.1.0.f.4.0.0.2.2.0.0.e2
M|George Latimer|D|H-NY-16|||50|e2.6a.12.0.10.4be.vt.0.0.9.7.1.u.6.0.0.2.2.0.0.e3
M|Barry Loudermilk|R|H-GA-11|||4z|du.5k.31.2.j.0.0.2.6.1i.6.3.w.6.0.0.3.4.5.0.e4
M|Burgess Owens|R|H-UT-4|||4x|ci.ep.1s.m.11.0.0.0.1.3h.3.1.14.g.0.0.2.2.5.0.e5
M|Eleanor Holmes Norton|D|H-DC-0|||4v|ew.2.e.0.1.0.0.0.8.2r.3.2.0.3.2.0.2.7.0.0.e6
M|Scott DesJarlais|R|H-TN-4|||4p|cr.dk.2i.0.l.0.0.1.4.1.b.8.0.1.1.1.2.3.3.0.e7
M|Christian D. Menefee|D|H-TX-18|||4m|d3.do.d.0.w.5im.0.0.0.4.0.0.2.0.0.0.2.1.0.0.e8
M|Jesús G. "Chuy" García|D|H-IL-4|||4j|cv.e4.11.0.w.0.0.1.4.12.6.0.k.c.0.0.2.4.0.0.e9
M|Rashida Tlaib|D|H-MI-12|||4h|es.16.2.0.8.5.m.1.2.1i.a.3.0.2.0.0.2.2.0.0.ea
M|Mark Harris|R|H-NC-8|||4h|e7.5a.11.0.h.d.4t.0.0.n.6.0.5.9.j.0.3.1.0.0.eb
M|Kweisi Mfume|D|H-MD-7|||46|da.b4.1l.0.16.0.0.2.3.e.8.7.y.2.0.0.2.3.0.0.ed
M|Laura Friedman|D|H-CA-30|||44|ea.5a.p.0.q.75.0.0.1.o.3.2.f.2.f.4.2.1.6.0.ee
M|Lateefah Simon|D|H-CA-12|||43|d9.c4.z.0.u.39.0.2.1.k.4.1.2.1.0.0.2.2.5.0.ef
M|Ayanna Pressley|D|H-MA-7|||43|en.20.5.0.a.0.c.1.1.27.5.4.0.5.0.0.2.5.0.0.eg
M|Clay Fuller|R|H-GA-14|||3y|dp.7s.25.0.q.2cw.q.0.0.4.1.0.14.2.0.0.2.0.0.0.eh
M|Greg Casar|D|H-TX-35|||3r|d0.dt.l.0.17.0.0.0.1.1e.7.1.20.e.0.0.2.2.0.0.ei
M|Michael Cloud|R|H-TX-27|||3q|dn.8a.1r.0.m.9.0.0.0.14.7.4.5.f.0.0.2.2.2.0.ej
M|Thomas P. Tiffany|R|H-WI-7|||3p|dy.6j.16.0.m.4.0.0.1.1c.a.4.i.4.0.0.2.3.8.0.ek
M|Herbert C. Conaway, Jr.|D|H-NJ-3|||3g|az.oe.3z.0.2a.0.e.0.0.k.0.5.0.4.0.0.2.1.0.0.el
M|LaMonica McIver|D|H-NJ-10|||3f|bn.jy.3j.0.1e.2.0.0.0.14.4.3.p.4.0.0.2.2.0.0.em
M|Aisha Wahab|D|H-CA-14|||35|ez.5.2.0.1.qc.27b.0.0.0.0.0.k.0.0.0.0.0.0.0.en
M|Josh Brecheen|R|H-OK-2|||2x|er.p.n.0.4.0.0.0.2.t.6.2.0.q.0.0.2.2.0.0.ep
M|Darline Graham|R|S-SC|||2g|b5.g5.30.75.s.0.0.0.0.i.0.0.0.0.0.0.0.0.0.0.er
M|Analilia Mejia|D|H-NJ-11|||2e|e5.5v.o.0.q.98.0.0.0.0.0.0.a.0.0.0.2.0.0.0.es
M|James C. Moylan|R|H-GU-0|||2c|et.0.z.0.0.0.0.0.0.17.9.4.5.2.0.0.3.1.d.0.et
M|Pablo José Hernández|D|H-PR-0|||1r|dd.au.1k.0.r.0.0.0.0.u.1.0.0.0.1.0.2.2.0.0.eu
M|Luz M. Rivas|D|H-CA-29|||1p|cy.cm.25.0.1e.0.0.0.0.9.4.0.4s.2.1.0.2.2.7.0.ev
M|James Gallagher|R|H-CA-1|||l|ef.3c.1h.0.a.0.0.0.0.g.0.0.1e.0.0.0.3.1.0.0.ew
M|Kimberlyn King-Hinds|R|H-MP-0|||l|eq.19.a.0.1.0.0.0.0.6.0.2.0.6.0.0.3.0.0.0.ex
M|Aumua Amata Coleman Radewagen|R|H-AS-0|||i|ev.5.e.0.1.0.0.0.0.5.0.c.0.0.0.0.3.3.13.0.ey
M|Everton Blair Jr.|D|H-GA-13|||7|eo.24.0.0.9.0.0.0.0.0.0.0.0.0.0.0.0.0.0.0.ez
L|Gregory Sunstrum|D|Brownstein Hyatt Farber Schrec|||ji|47.o9.6c.on.0.2sm.2j.1o.13.2u.p.3u.1h.2.0.0.2
L|Elizabeth Craddock|D|Holland & Knight LLP|||ji|48.m3.1ag.lv.0.36n.v.16.k.p.2.37.12.1.0.0.a.0.0.3.0.2
L|Timothy Molino|D|Tiber Creek Group|||ji|49.oy.1c.pw.0.4o2.y.3q.b.ou.z.ih.26.1.0.0.0.0.0.1.0.1.0.0.0.c
L|Jeanne Haggerty|R|Williams And Jensen, PLLC|||jh|4a.os.25.p6.0.2j3.18.19.d.e8.p.8l.2o.1.0.0.1e
L|Hazen Marshall|R|Marshall & Popp, LLC|||jg|4b.p4.u.q1.0.62w.11.2u.7.xv.12.ha.3f.1.0.0.0.0.1
L|William Dunham|R|Brownstein Hyatt Farber Schrec|||jg|4c.oq.2h.oq.0.21l.14.1r.q.8a.q.6w.1z.2.1
L|John Stipicevic|R|Cgcn Group, LLC|||jg|4d.nu.cn.oc.0.3o0.1n.9c.f.dc.t.dc.3u.1.0.0.0.1
L|Sean Richardson|D|Tiber Creek Group|||jf|4e.ne.kc.p0.0.3ww.x.2b.f.46.f.3q.0.2.0.0.0.0.0.0.0.0.0.0.0.a
L|Cynthia Brown|D|Forbes-Tate|||jf|4f.o2.9h.op.0.5pf.2e.3m.j.l2.13.6t.31.1.0.0.0.1
L|Stoney Burke|R|Aquia Group Inc.|||jf|4g.oh.3k.op.0.3on.10.1c.2.1a8.1k.bm.4x.2.0.0.0.0.0.0.0.3
L|Leslie Zelenko|D|Kountoupes Denham Carr & Reid|||jf|4h.ni.ig.ol.0.2mz.u.y.a.2v.h.48.c.2.0.0.a
L|Scott Nelson|M|K&L Gates, LLP|||jf|4i.nl.gu.nd.0.1aj.1c.2h.u.3mh.7g.dp.5e.1.0.0.z.1
L|Kathryn Mills|D|Monument Advocacy|||je|4j.od.4u.pa.0.2np.1c.y.r.dt.w.9n.13.1.0.0.26
L|Elizabeth Bennett|R|Forbes-Tate|||je|4k.mi.10h.og.0.24r.14.15.8.3f.i.a.1.4.0.0.0.0.1
L|Saathvik Alety|R|Federal Hall Policy Advisors|||je|4l.nl.gr.pv.0.3ke.1e.11.f.xo.1t.a.1.3
L|Leslie Pollner|D|Holland & Knight LLP|||je|4m.ns.di.o3.0.44g.1n.1i.w.6x.i.3h.17.2
L|Michael Smith|D|Cornerstone Government Affairs|||je|4n.od.4s.oy.0.5ic.1w.x.m.3gc.20.39b.n0.0.0.0.2i.2
L|Kelsey Griswold-Berger|R|Arentfox Schiff LLP|||je|4o.lj.1ks.n7.0.1kv.15.58.15.2m.4.5.2.1.5.0.0.1
L|Noah Marine|D|Invariant LLC|||jd|4p.o5.81.pm.0.3z0.w.1c.m.c2.v.14.r.2
L|Carlos Jackson|D|Cornerstone Government Affairs|||jd|4q.oc.57.pk.0.34a.w.z.b.f9.1e.4l.k.1.0.0.19.0.0.0.0.1
L|Timothy Hannegan|D|Penn Avenue Partners|||jc|4r.o7.79.os.0.577.1a.2q.v.14i.12.hi.4e.0.0.0.48.0.1.0.0.b
L|Madison Smith|R|Cozen O'Connor Public Strategi|||jc|4t.nz.ae.oo.0.37s.1k.q.17.4g.6.1v.k.3.1
L|Barry Lasala|D|Avoq, LLC|||jc|4u.o0.ab.ok.0.47w.1a.1l.7.kk.y.ak.3j.1.0.0.5.0.1
L|Bradford Cheney|D|The Majority Group, LLC|||jb|4v.os.24.pp.0.4f4.c.2.4.eg.t.9s.21.2.0.0.2w.0.1.0.0.2
L|Rosemary Gutierrez|D|Mehlman Consulting, Inc.|||jb|4w.mo.x5.o8.0.3kr.4i.ds.14.1d.a.1t.0.0.2.0.a
L|Keith Castaldo|D|Avoq, LLC|||jb|4y.oa.64.p4.0.3jm.14.17.h.5z.f.69.1w.2.0.0.0.0.0.0.0.1
L|Nicole Venable|D|Invariant LLC|||ja|4z.nk.hd.o3.0.2i5.v.19.h.j1.10.1ux.1m.1.0.0.26
L|Bart Stupak|D|Venable LLP|||ja|50.lw.1dx.ml.0.1h0.d.19.d.49.g.1e.2.0.0.2.a.1
L|Cheryl Jaeger|R|Crossroads Strategies, LLC|||ja|51.ng.jl.nm.0.20q.1z.3z.t.d0.o.4o.1n.1.2.0.0.0.0.0.1
L|Daniel Zawitoski|D|Tiber Creek Group|||ja|52.or.28.po.0.3rb.17.3d.e.eq.15.8c.2a.1.0.0.5.0.0.0.0.1
L|Dean Rosen|R|Mehlman Consulting, Inc.|||ja|53.nz.ah.oh.0.37s.3u.cx.13.wp.11.p1.53.0.0.0.19.0.0.1
L|Sean Joyce|R|Atlas Crossing LLC|||ja|54.ne.kp.ob.0.364.1y.3s.11.g1.12.2i.u.1.1
L|John Twomey|R|Tiber Creek Group|||j9|55.n3.pm.o1.0.2z3.x.2m.a.av.l.23.p.2
L|Thomas Koonce|D|Rich Feuer Anderson|||j9|56.or.29.pr.0.485.1e.5.9.f1.13.6z.1p.1.3.0.k
L|Mary Reid|R|Kountoupes Denham Carr & Reid|||j9|57.nb.lx.ol.0.3ij.14.1r.r.tr.1f.5c.3.2.0.0.0.0.0.0.1.1
L|Todd Bertoson|R|Capitol Hill Policy Group LLC|||j9|58.mw.st.o0.0.2s7.o.2l.p.fu.i.14.l.1.0.0.0.0.0.2.0.4
L|Jeff Mackinnon|R|Farragut Partners LLP|||j9|59.o2.9i.om.0.35i.20.p.a.1zf.30.nb.2y.1.1.0.a
L|Brittan Specht|R|Michael Best Strategies LLC|||j9|5a.mk.yz.nb.0.3w8.1z.v.s.k.3.11.9.0.s.0.0.0.0.0.0.9
L|Jeffrey Forbes|D|Forbes-Tate|||j8|5b.o8.6w.os.0.4cl.1p.2z.a.1be.1f.mg.7s.0.0.0.1m.1.0.0.0.0.0.0.0.1j
L|Brian McGuire|R|Brownstein Hyatt Farber Schrec|||j8|5c.p2.11.pe.0.4fk.34.1q.15.78.k.cy.2q.1.0.0.0.1
L|Janice Bashford|D|Arnold & Porter Kaye Scholer L|||j8|5d.nw.cb.nx.0.157.i.1k.h.ev.n.h6.2d.0.3.0.x.0.0.0.0.1
L|Joshua Teitelbaum|D|Akin Gump Strauss Hauer & Feld|||j8|5e.nz.ar.o2.0.3vm.13.h.f.52.10.6m.2f.2.0.0.2.1
L|Rick Murphy|R|Forbes-Tate|||j7|5f.nq.e8.ol.0.40t.1q.2z.f.qe.v.3w.1b.1.0.0.0.1
L|Mary Beal|R|Kountoupes Denham Carr & Reid|||j7|5g.ne.k7.pg.0.3pc.14.1g.f.8m.r.p.1.2
L|Kirsten Chadwick|R|Fierce Government Relations|||j7|5h.oa.5v.ov.0.4i5.2f.9j.x.2d0.27.ps.7f.0.0.0.5.0.2
L|Scott Shewcraft|D|Mindset Advocacy, LLC|||j7|5i.oa.5s.ph.0.44u.1t.n.n.9h.m.2g.11.1.0.0.z
L|Joseph Bushong|D|Invariant LLC|||j6|5j.mq.vw.ns.0.2s7.m.1k.o.19.5.4l.4.3.0.0.0.0.0.0.0.1
L|Michael Rogers|D|Greenberg Traurig, LLP|||j6|5k.o6.7n.p4.0.2wt.s.d.c.9o.c.12.h.2.0.0.c.0.0.0.0.0.0.0.0.7
L|Joel White|R|Horizon Government Affairs|||j6|5l.ni.il.nv.0.1ve.x.14.c.164.17.hi.4t.1.0.0.0.0.0.1.0.0.5.0.1
L|Katherine Monge|D|Capitol TAX Partners, LLP|||j6|5m.nm.gi.pa.0.3ha.14.j.5.6t.o.2s.1.1.1.0.f.0.0.0.0.1
L|Erik Olson|D|Venn Strategies|||j6|5n.mt.ui.nx.0.2nl.o.d.z.8u.y.1j.c.1.5.0.0.1.0.0.2.0.0.1.1
L|Harold Hancock|R|Brownstein Hyatt Farber Schrec|||j5|5o.o9.6b.oo.0.651.2d.1l.x.ia.z.2h.29.1.0.0.0.1
L|Charles French|M|Cozen O'Connor Public Strategi|||j5|5p.os.1y.py.0.505.1s.7.12.m7.1m.3x.1c.3.0.0.0.0.1
L|Mark Williams|R|Ferox Strategies|||j4|5q.nz.ak.o5.0.48z.19.8.m.7x.i.ih.1c.3.1.0.0.1.0.0.1.0.0.2.0.f
L|Joel Roberson|R|Holland & Knight LLP|||j4|5r.no.fc.no.0.44y.10.2j.x.3h.d.5f.2n.0.0.0.0.1.0.6
L|Zach Deatherage|R|Akin Gump Strauss Hauer & Feld|||j4|5s.mq.w2.n4.0.1w9.1n.1f.p.1u.2.18.p.5
L|John Green|R|Crossroads Strategies, LLC|||j4|5t.na.me.o6.0.2w9.1f.6z.v.gw.q.5f.f.0.0.0.3k.0.1.0.0.0.0.3
L|LEA Sulkala|D|Resolution Public Affairs, LLC|||j4|5u.nz.ap.o4.0.3fs.10.1o.5.ip.b.9n.36.1.1
L|Charles Cooper|R|Brumidi Group|||j4|5w.mc.14f.pg.0.4ir.p.2a.b.99.h.0.2.2.0.0.0.0.0.0.0.0.0.2
L|Chris Giblin|R|OGR|||j3|5x.ot.1u.pu.0.3d2.1f.48.p.13j.1r.6e.1n.1.0.0.2
L|Beau Schuyler|D|Thorn RUN Partners|||j3|5y.of.3y.oq.0.5bx.y.m.a.q9.13.g1.3i.0.2.0.p
L|Brady King|D|NVG, LLC|||j3|5z.lz.1ci.mv.0.17w.c.p.5.bu.1c.2k.5.6.0.0.1w.0.0.0.0.0.0.0.0.8
L|Constantine Hingson|R|Mehlman Consulting, Inc.|||j3|60.m5.18w.n8.0.26o.3o.9k.10.50.e.20.4.1.2
L|Michael Williams|D|The Williams Group|||j3|61.o8.6v.os.0.40o.x.1n.i.1oy.1y.lt.6k.0.0.0.9q.1
L|Jeffrey Billman|R|Axadvocacy Government Relation|||j3|62.nc.lf.oa.0.20p.u.11.9.5q.7.2s.o.4
L|Reginald Babin|D|Akin Gump Strauss Hauer & Feld|||j3|63.o0.a3.ob.0.1xg.11.r.i.3u.n.4b.1m.1.1.0.5.1.0.0.0.2
L|Maia Estes|D|Invariant LLC|||j2|64.nk.hk.o6.0.2fk.n.11.d.ns.1g.ct.1b.1.0.0.1o.0.0.0.0.1
K|Sanofi U.s.|U||||jw|2k.lgx.26.1i.0.4.0.0.4.3.2.3.c
K|American Academy Of Family Physicians|U||||jw|2l.azp.60.35.0.3.5.0.0.0.8.8.7
K|American Academy Of Pediatrics|U||||jv|2m.3c5.4h.2j.0.9.3.0.0.0.3.3.r
K|Nucor Corporation|U||||ju|2n.7ia.p.m.19.0.4.0.0.3.0.0.e
K|Associated General Contractors Of America|U||||jt|2o.2kv.5u.3g.0.c.3.0.0.0.6.8.m
K|Marathon Petroleum Corporation|U||||js|2p.9z6.1m.14.0.k.0.0.1.2.0.0.e
K|National Shooting Sports Foundation|U||||jr|2q.lon.78.35.b4.0.0.0.0.0.1.1.3
K|Occidental Petroleum Corporation|U||||jr|2r.xt5.4.3.9cy.4.0.0.0.0.0.0.i
K|Nuclear Energy Institute|U||||jr|2s.8r0.45.2f.i.1.7.0.0.0.2.2.a
K|Ncta, The Internet & Television Association|U||||jr|2t.1c8e.8j.3p.0.1.3.1f.0.0.0.0.f
K|CMS Energy Corp|U||||jr|2u.3ck.5l.3a.a.4.0.0.0.1.0.0.6
K|Solana Policy Institute|U||||jq|2v.45g.1l.1b.1dl.0.0.0.0.0.0.0.3
K|Walmart Inc|U||||jp|2w.ug8.1i.12.0.2.1.0.b.d.0.0.15
K|Novartis|U||||jo|2x.omc.45.22.z.0.1.0.2.2.0.0.g
K|American Heart Association|U||||jo|2y.4ce.6s.30.0.7.2.0.0.0.4.4.c
K|American Electric Power|U||||jn|2z.r3.5.4.28.6.3.0.6.c.0.0.7
K|Pepsico|U||||jn|30.gdg.12.r.0.3.0.0.w.o.0.0.i
K|Southern Environmental LAW Center|U||||jm|31.26m.2n.1m.0.i.3.0.0.0.2.2.9
K|Giffords|U||||jm|32.1c4.81.3u.5xl.0.0.0.0.0.0.0.6
K|Tesla|U||||jm|33.60t.j.d.0.a.1.0.c.a.1.1.g
K|T-Mobile USA Inc|U||||jm|34.13lu.24.1n.q.0.0.0.b.d.0.0.4
K|International Fresh Produce Association|U||||jm|35.563.2a.1r.0.7.2.0.0.0.0.0.f
K|National Association of Broadcasters|U||||jm|36.11ow.2m.1i.0.1.8.c.0.0.0.0.5
K|Transportation Trades Department AFL-CIO|U||||jl|37.4hj.1t.1a.0.3.b.0.0.0.2.2.n
K|Calportland Company|U||||jk|38.2oy.8.8.3m.5.0.0.0.0.0.0.f
K|Mortgage Bankers Association|U||||jk|39.9ow.4a.2d.0.2.c.0.0.0.0.0.c
K|Novo Nordisk Inc.|U||||jk|3a.nha.i.e.22.1.2.0.0.0.0.0.d
K|Independent Petroleum Association Of America|U||||jj|3b.22q.1v.x.0.7.7.0.0.0.0.0.7
K|Aerospace Industries Association Of America Inc|U||||jj|3c.5ws.1a.z.0.3.8.0.0.0.2.2.g
K|Earthjustice|U||||jj|3d.14y.77.3p.0.1u.5.0.0.0.1.a.6
K|Southwest Airlines|U||||ji|3e.66i.1b.q.2.3.1.0.1.2.0.0.b
K|Uber Technologies Inc.|U||||ji|3f.d2p.w.n.1t.0.0.0.3.5.0.0.e
K|Reproductive Freedom For ALL|U||||ji|3g.t6.50.2c.156.1.0.0.0.0.0.0.f
K|PHRMA|U||||jh|3h.7ia.n.h.7s.0.2.0.0.0.0.0.7
K|International Union Of Operating Engineers|U||||jh|3i.1h5.1h.11.cqk.0.0.0.0.0.0.0.8
K|Motion Picture Association|U||||jh|3j.9u6.1u.1e.a.0.3.g.0.0.0.0.8
K|National Milk Producers Federation|U||||jg|3k.4dm.1z.19.0.3.5.0.0.0.2.2.e
K|Cummins Inc.|U||||jg|3l.9ii.21.1b.0.3.0.0.2.3.0.0.m
K|National Association For GUN Rights|U||||je|3m.302.8d.44.5z.0.1.0.0.0.0.0.3
S|Earn International Union Of Operating Engineers|U|super PAC||||0.3fpq
C|Republican National Committee|R|party national committee||||lci.1n
C|Grow The Majority|R|joint fundraising committee||||457.13
N|The PAC for America's Future|U|527 political org||||1qx9
N|National Rural Water Association|U|501(c)(6)||||13et
F|Taipei Economic and Cultural Representative Offi|U|TAIWAN||||5r
A|HUD|U|Executive agency||||3az
A|FCC|U|Executive agency||||2gs
A|FTC|U|Executive agency||||222
A|CFPB|U|Executive agency||||1fj
H|House Committee on Ethics|U|HSSO||||a
H|House Select Subcommittee to Investigate the Rem|U|HSQJ||||7
B|National Association Of Realtors|U|Form 3L bundler||||6u
`;
const EA0 = [
"8k.22.0.2bc 8k.n.0.2bc 8k.4a.0.2bc 8l.4j.0.g7c 8l.4h.0.ct4 8l.4g.0.ccg 8m.25.0.7ps 8m.4a.0.5sc 8m.3e.0.50k 8n.1f.0.weo 8n.v.0.i4s 8n.70.0.hwg 8o.56.0.5sc 8o.2g.0.3uw 8o.3t.0.2p8 8p.l.0.8hk 8p.e.0.6ek 8p.i.0.60o 8q.53.0.6k4 8q.22.0.5sc 8q.67.0.5sc 8r.1k.0.a6o 8r.25.0.5eg 8r.22.0.4mo 8s.3n.0.5sc 8s.2h.0.438 8s.3.0.1xg 8t.32.0.6k4 8t.31.0.3uw 8t.3t.0.2w6 8u.1l.0.6k4 8u.31.0.334 8u.3u.0.1jk 8v.1l.0.kak 8v.4h.0.ei8 8v.3r.0.5sc 8w.4h.0.8kc 8w.3r.0.7ps 8w.5j.0.4mo 8x.u.0.g7c 8x.49.0.f8m 8x.2b.0.7ps 8y.3k.0.af0 8y.4h.0.7ps 8y.34.0.6k4 8z.i.0.f8m 8z.1n.0.7ps 8z.j.0.668 90.1l.0.n8o 90.31.0.7ps 90.76.0.3vg 91.7g.0.668 91.78.0.48s 91.25.0.3uw 92.4h.0.48s 92.2g.0.2p8 92.3t.0.2bc 93.3k.0.bko 93.4h.0.99c 93.31.0.4mo 94.4h.0.d48 94.1l.0.7bw 94.p.0.3h0 95.3t.0.67m 95.9.0.2bc 95.22.0.1xg 96.3r.0.6r2 96.2.0.4mo 96.3a.0.4fq 97.u.0.uv4 97.1f.0.bko 97.16.0.9n8 98.31.0.bko 98.32.0.bko 98.11.0.bhw 99.53.0.9lc 99.11.0.6gn 99.25.0.60o 9a.u.0.e4c 9a.4u.0.668",
"9a.16.0.2bc 9b.31.0.a14 9b.7o.0.3uw 9b.54.0.1yc 9c.2g.0.naw 9c.4h.0.i20 9c.7m.0.8vg 9d.1e.0.4mo 9d.4h.0.2p8 9d.1l.0.2p8 9e.u.0.k50 9e.12.0.ew4 9e.2k.0.aq4 9f.25.0.48s 9f.78.0.48s 9f.4t.0.3h0 9g.1r.0.4mo 9g.5u.0.3uw 9g.2n.0.3h0 9h.7d.0.n5c 9h.21.0.gz4 9h.7i.0.ftg 9i.4h.0.7ps 9i.5i.0.1jk 9j.2.0.48s 9j.z.0.3h0 9j.59.0.334 9k.44.0.7wq 9k.32.0.7ps 9k.11.0.7eo 9l.a.0.1jk 9l.4h.0.1jk 9l.3t.0.1jk 9m.1.0.di4 9m.16.0.c6w 9m.1m.0.asw 9n.i.0.a3w 9n.m.0.70s 9n.3c.0.3uw 9o.1l.0.bt0 9o.31.0.5sc 9o.5k.0.5eg 9p.4e.0.jg0 9p.11.0.b9k 9p.10.0.6ek 9q.26.0.5sc 9q.a.0.4s8 9q.22.0.3uw 9r.1g.0.7ps 9r.e.0.6k4 9r.12.0.668 9s.u.0.1xg 9s.3n.0.1jk 9s.12.0.1jk 9t.n.0.668 9t.p.0.668 9t.38.0.5hx 9u.k.0.2et 9u.1f.0.2bc 9u.2m.0.1xg 9v.3g.0.2bc 9v.25.0.1xg 9w.1f.0.k28 9w.1n.0.jag 9w.12.0.jag 9x.5i.0.99c 9x.n.0.7sk 9x.44.0.6k4 9y.6d.0.e21 9y.0.0.86g 9y.1o.0.83o 9z.31.0.cqc 9z.1l.0.byk 9z.3k.0.asw a0.4t.0.3uw a0.31.0.2p8 a0.7n.0.1yz a1.u.0.d48 a1.7.0.9vk a1.4m.0.6y0",
"a2.5o.0.2bc a2.5y.0.1xg a2.7j.0.1jk a3.1z.0.86g a3.12.0.6sg a3.16.0.5ms a4.7.0.6ek a4.61.0.5eg a4.4c.0.48s a5.4b.0.334 a5.2z.0.1jk a6.12.0.bt0 a6.20.0.41u a6.s.0.2bc a7.1f.0.7ps a7.12.0.7bw a7.1.0.4mo a8.1n.0.3jw a8.4z.0.2p8 a8.3.0.1xg a9.2g.0.nzw a9.4j.0.ir0 a9.31.0.fz0 aa.k.0.11yo aa.35.0.cvw aa.61.0.bt0 ab.11.0.aq4 ab.5m.0.9n8 ab.32.0.7ps ac.2g.0.7ps ac.4h.0.668 ac.6p.0.3uw ad.s.0.9n8 ad.2a.0.9ew ad.1r.0.9aq ae.25.0.2p8 ag.2g.0.cvw ag.53.0.a8r ag.n.0.9n8 ah.r.0.joc ah.1f.0.ipm ah.8.0.gmm ai.5n.0.1jk ai.2e.0.1jk ai.3h.0.1jk aj.1n.0.af0 aj.1h.0.8vg aj.i.0.7bw ak.2v.0.af0 ak.1a.0.60o ak.z.0.53c al.i.0.jzg al.23.0.c1c al.2a.0.a9g am.l.0.ffk am.s.0.9n8 am.2a.0.8n4 an.l.0.iio an.2a.0.9n8 an.1g.0.8hk ao.64.0.1jk ap.u.0.9n8 ap.v.0.2bc ap.3i.0.1xg ar.z.0.asw ar.i.0.ac8 ar.1n.0.a14 as.2l.0.hd0 as.g.0.668 as.m.0.3h0 at.3e.0.f0a at.4h.0.6y0 at.1l.0.58w au.0.0.50k au.j.0.1jk au.e.0.1jk av.35.0.1xg aw.12.0.93s aw.t.0.4h4 aw.3x.0.3uw",
"ax.9.0.3uw ax.1v.0.30c ax.13.0.2bc ay.1l.0.3uw ay.4h.0.334 ay.2g.0.2bc az.1j.0.3l6 az.q.0.2p8 az.37.0.1qi b0.0.0.asw b0.3c.0.asw b0.3o.0.93s b1.n.0.7y4 b1.27.0.41u b1.45.0.3uw b2.q.0.9n8 b2.1n.0.92e b2.2k.0.8c0 b3.1l.0.a14 b3.31.0.8c0 b3.44.0.6bs b4.67.0.5eg b4.r.0.1xg b4.1c.0.1jk b5.1.0.mzs b5.5.0.i20 b5.u.0.hz8 b6.1l.0.ay3 b6.2e.0.58w b6.5r.0.2bc b7.5u.0.2bc b7.27.0.1xg b8.11.0.7hg b8.a.0.70s b8.10.0.53c b9.16.0.bko b9.1r.0.6sg b9.s.0.4mo ba.6u.0.3h0 ba.3c.0.2jo bb.3h.0.6ek bb.53.0.5ms bb.4h.0.3wf bc.0.0.j7o bc.z.0.ct4 bc.2m.0.6mw bd.2.0.1jk be.1s.0.3ny be.45.0.2cq be.4h.0.24e bf.e.0.af0 bf.12.0.8y8 bf.16.0.4mo bg.13.0.2p8 bg.o.0.2bd bg.6.0.1xg bh.2.0.6li bh.2f.0.4mo bh.2r.0.48s bi.4q.0.a3w bi.3x.0.93s bi.2h.0.70s bj.56.0.7bw bj.5g.0.50k bj.26.0.1xg bk.6t.0.8hk bk.1l.0.6y0 bk.4h.0.1xg bl.2b.0.a14 bl.1f.0.3uw bl.e.0.334 bm.n.0.1jk bn.4o.0.2p8 bn.4b.0.2bc bn.5e.0.1jk bo.7n.0.1jk bp.j.0.mrg bp.4n.0.i7k bp.16.0.ei8 bq.l.0.5eg"
].join(" ");
const EA1 = [
"bq.1.0.4tm bq.1a.0.48s br.1n.0.2p8 br.2l.0.2bc br.i.0.2bc bs.4j.0.bko bs.4h.0.8hk bs.1l.0.6k4 bt.1l.0.jwo bt.4j.0.iio bt.4h.0.ei8 bu.s.0.7bw bu.k.0.5eg bu.1f.0.5eg bv.e.0.690 bv.1r.0.4s8 bv.2l.0.4mo bw.4g.0.2p8 bx.5c.0.a3w bx.r.0.8y8 bx.3t.0.7ps by.n.0.a14 by.10.0.6r2 by.6.0.48s bz.7u.0.334 bz.2w.0.1jk c0.3r.0.9n8 c0.2g.0.8kc c0.3t.0.7r6 c1.54.0.334 c1.53.0.1jk c1.6j.0.1jk c2.l.0.di4 c2.1g.0.7ps c2.68.0.7ps c3.i.0.4mo c3.37.0.48s c3.2m.0.3bg c4.1o.0.48s c4.3q.0.334 c5.1l.0.99c c5.11.0.334 c5.4h.0.1xg c6.22.0.8hk c6.31.0.334 c6.n.0.2bc c7.i.0.2bc c8.23.0.2bc c8.4q.0.1xg c8.0.0.1jk c9.l.0.50k c9.1n.0.4mo c9.4x.0.2w6 ca.4h.0.1qi ca.6j.0.1jk ca.1l.0.1jk cc.55.0.7t9 cc.s.0.5sc cc.i.0.53c cd.5m.0.83o cd.32.0.7ps cd.44.0.668 ce.4.0.5sc ce.z.0.4pg ce.2h.0.1jk cf.1d.0.q5o cf.6.0.c6w cf.28.0.7ps cg.12.0.8pw cg.3n.0.7wq cg.7b.0.50k ch.4h.0.334 ch.1l.0.1xg ch.52.0.1xg ci.6w.0.7ps ci.85.0.7iu ci.2e.0.4mo cj.1.0.5sc cj.4k.0.4mo cj.3a.0.48s",
"ck.1l.0.iha ck.31.0.4mo ck.3e.0.48s cm.4d.0.4mo cm.l.0.334 cn.k.0.334 cn.q.0.2p8 cn.5.0.2p8 co.11.0.dno co.22.0.70s co.2m.0.4mo cp.7g.0.1jk cq.12.0.avo cq.42.0.a9g cq.2.0.7k8 cr.4q.0.8vg cr.7a.0.334 cr.3x.0.334 cs.2g.0.asw cs.1l.0.7lm cs.64.0.5eg ct.a.0.jd8 ct.5i.0.a6o ct.6h.0.8it cu.m.0.3uw cv.l.0.asw cv.40.0.5eg cv.29.0.2p8 cw.b.0.ct4 cw.3w.0.9vk cw.6f.0.9q0 cx.e.0.c8a cx.8f.0.3h0 cx.7d.0.2te cy.i.0.1xg cz.3e.0.48s cz.1l.0.334 cz.10.0.2p8 d0.6q.0.334 d0.61.0.334 d0.4c.0.2ia d1.b.0.cks d1.1d.0.6sg d1.5p.0.6jf d2.52.0.6r2 d2.5y.0.4mo d2.2x.0.48s d4.4.0.8vg d4.4x.0.7iu d4.d.0.6k4 d5.z.0.anc d5.2m.0.7k8 d5.36.0.7bw d6.1l.0.6oq d6.1q.0.668 d6.3j.0.5sc d7.s.0.b16 d7.16.0.8vd d7.u.0.5sc d8.1p.0.cmv d8.83.0.83o d8.3f.0.3uw d9.3o.0.60o db.13.0.3uw db.12.0.3uw db.1n.0.2bc dc.3o.0.4fq dc.2i.0.2bc de.5x.0.7jv de.5.0.5eg de.36.0.3uw df.21.0.2p8 dg.3m.0.asw dg.1i.0.aq4 dg.7.0.5eg dh.s.0.1xg di.9.0.guy di.s.0.7wq di.6p.0.2w6 dj.2g.0.1jk",
"dl.u.0.1xg dl.5a.0.1jk dl.2r.0.1jk dm.59.0.1jk dr.6.0.1jk dt.3u.0.4mo dt.53.0.4ht du.17.0.byk du.7l.0.9n8 du.47.0.7ps dw.5d.0.vmw dw.7f.0.t38 dw.l.0.kg4 dx.1j.0.8pw dy.1t.0.334 dy.7y.0.1jk dz.2.0.99c dz.0.0.668 dz.1t.0.5eg e1.68.0.3h0 e1.4k.0.1xg e3.4q.0.3uw e3.5a.0.334 e4.2g.0.zhs e4.4h.0.a14 e4.64.0.41u e5.2k.0.1xg e5.7f.0.1jk ea.24.0.ftg ea.4j.0.ffk ea.2l.0.ei8 ec.7n.0.5sc ec.t.0.48s ec.2n.0.3h0 ef.76.0.6li ef.6x.0.6d6 ef.4l.0.5bo el.16.0.5eg el.6u.0.42k el.9.0.3h0 em.13.0.1xg er.16.0.83o er.3a.0.3uw er.4u.0.3h0 8n.1a.1.kd 8n.2.1.gi 96.1f.1.9w 96.3a.1.9f 97.1f.1.cz 98.31.1.99 98.1k.1.8q 9d.2a.1.7p 9e.1f.1.t7 9e.k.1.d0 9p.10.1.c5 9p.u.1.9v 9t.4h.1.89 9t.3t.1.7v 9w.1f.1.12w 9w.3p.1.83 9z.1w.1.8h a8.25.1.e6 a8.l.1.dy aa.k.1.jg aa.7e.1.fu ab.a.1.b3 ab.r.1.7j ah.r.1.bd ah.4m.1.99 aj.1g.1.93 aj.17.1.85 ak.1f.1.bt am.s.1.8k an.28.1.7l as.k.1.jr as.7e.1.fu b2.1g.1.aj b2.17.1.91 b5.19.1.d0 b5.3p.1.cu",
"bi.2h.1.8i bl.2b.1.co bl.2z.1.a6 bp.1b.1.9i bp.6.1.9a bq.12.1.e9 bq.y.1.9r bu.1f.1.jg cr.l.1.71 cr.4.1.70 cs.2a.1.7p cw.2a.1.9y cw.5p.1.82 cy.1c.1.96 cy.3b.1.8y cz.2a.1.7p d1.2a.1.80 di.9.1.8j dn.19.1.a5 dn.1.1.94 du.47.1.au du.17.1.au dw.40.1.9w dw.3a.1.9e ec.8.1.7r ec.7n.1.72 er.4u.1.1wi er.35.1.xq ev.2r.1.d6 ev.5.1.8p 8k.n.2.1f8 8l.4j.2.7e7 8n.3.2.jfh 8o.2g.2.3ix 8p.12.2.2ai 8q.53.2.2sz 8r.a.2.3t5 8s.3n.2.20v 8t.25.2.1mr 8v.4h.2.2sk 8w.4h.2.4qx 8x.u.2.270 8y.4h.2.5l3 8z.35.2.ze 91.7r.2.2bv 92.4h.2.28g 93.4h.2.5l3 94.4h.2.6ub 96.53.2.14e 97.u.2.24q 98.53.2.6k8 99.53.2.53q 9a.4u.2.3hx 9c.4h.2.b26 9d.4h.2.3cn 9e.12.2.4l1 9f.25.2.1wj 9h.2n.2.1ww 9j.2.2.1ns 9k.32.2.282 9m.2a.2.3ze 9n.60.2.1rb 9p.10.2.3d1 9t.53.2.2eu 9w.2l.2.7jd 9x.a.2.1i5 9y.3.2.1pr 9z.4h.2.7jh a1.2a.2.2ve a3.12.2.3sz a4.7.2.14g a7.8.2.1zy a9.2g.2.f8p aa.i.2.1ex ab.a.2.3b3 ac.4h.2.3wr ad.2a.2.1q1 ag.53.2.314 aj.3.2.161 ak.1p.2.398"
].join(" ");
const EA2 = [
"al.2a.2.441 am.2a.2.2cu an.2a.2.4vj ar.g.2.180 as.2l.2.bew at.4h.2.3wr aw.12.2.2ai ax.4.2.zu ay.4h.2.z6 b1.n.2.5h2 b4.67.2.1g6 b5.g.2.320 b6.3l.2.16h b8.a.2.297 b9.2a.2.1tf bb.53.2.2eu bc.3.2.3ml be.4h.2.1ea bf.4.2.zu bh.2.2.2tv bi.2h.2.32n bp.2a.2.1uh bq.1a.2.1rn br.2l.2.1j1 bs.4h.2.5l3 bt.4j.2.5t5 bu.1f.2.1if bv.2l.2.17y bx.4o.2.3r8 by.n.2.269 c5.4h.2.1ea c9.2l.2.so cc.2.2.1vx cd.32.2.1c2 ce.4.2.2hl cf.1d.2.270 cg.2n.2.13d ch.4h.2.148 ci.2g.2.1mf cj.4u.2.2bp cq.3.2.2qb ct.7.2.2g2 cu.m.2.wf cw.2.2.2cw cy.i.2.1jg cz.a.2.25n d1.5a.2.5fy d4.5.2.1vl d8.1p.2.7ap dg.7.2.1km dt.53.2.1yo dz.1t.2.ccs e1.35.2.ze ef.4o.2.3y0 8k.js.3.3ls8 8l.jt.3.3o3k 8m.k1.3.5lp 8n.jr.3.3r14 8o.jz.3.eg0 8p.jr.3.1063 8q.js.3.99c 8r.js.3.ffk 8s.jr.3.bko 8t.jz.3.eg0 8u.k1.3.7oe 8v.js.3.5le 8w.jt.3.6324 8x.k8.3.1jk 8y.k4.3.7ps 8z.jr.3.3dj 90.js.3.asw 91.jt.3.5sc 92.jz.3.eg0 93.k4.3.7ps 94.k4.3.99c 95.js.3.af0 96.j1.3.1cm 97.jw.3.bko 98.js.3.a14 99.js.3.2p8",
"9a.jw.3.rs 9b.jt.3.3uw 9c.k4.3.e9w 9d.k7.3.8hk 9e.jw.3.jag 9f.jt.3.rs 9g.jt.3.1jk 9h.ju.3.n6u 9i.js.3.2bc 9j.jr.3.ffk 9k.k6.3.2xk 9l.js.3.1aao 9m.k3.3.80w 9n.jx.3.2mg 9o.js.3.334 9p.js.3.3p1m 9q.js.3.1b2g 9r.jw.3.1jk 9s.jz.3.4y2 9t.k1.3.ens 9u.jz.3.bzc 9v.js.3.2p8 9w.jr.3.x5c 9x.js.3.l0y 9z.js.3.iio a0.js.3.8hk a1.jx.3.99c a3.ju.3.bko a4.k5.3.bko a5.js.3.a14 a7.jr.3.n5c a8.jr.3.fk5 a9.j2.3.2cvk aa.jx.3.1aao ab.js.3.2bc ac.k4.3.5eg ad.jr.3.k96 ae.js.3.5sc af.js.3.rs ag.j1.3.g7c ah.ju.3.bko ai.jt.3.dw aj.jr.3.ffk ak.jy.3.ffk al.jr.3.cqc am.jr.3.xra ao.jt.3.go aq.k0.3.rs ar.jr.3.wb7 as.jr.3.4c9 at.js.3.83o au.k8.3.rs av.jr.3.4iz aw.jr.3.94m ax.k8.3.1jk ay.jt.3.2yi b0.ju.3.5sc b1.k6.3.rs b3.js.3.3khq b4.k4.3.dw b5.jr.3.uv4 b6.jt.3.2w6 b7.jt.3.15o b8.js.3.2s00 b9.jx.3.7ps ba.k8.3.rs bb.jt.3.vep bc.jr.3.3jgu bd.jz.3.eg0 be.k4.3.1xg bf.k8.3.1jk bg.jw.3.rs bh.jr.3.8vg bi.jr.3.twe bj.jt.3.1xg bl.k8.3.dw bm.js.3.rs bn.js.3.aly bo.j1.3.d8e bp.k3.3.cyo",
"bq.ju.3.3uw br.jr.3.di4 bs.k4.3.7ps bt.jt.3.3778 bu.jw.3.bko bv.jr.3.a4l bw.jt.3.yq bx.k0.3.8hk by.jv.3.1jk bz.k2.3.1jk c0.jt.3.7bw c1.k0.3.rs c2.ju.3.5k0 c3.jr.3.kqj c4.jr.3.3uw c5.jt.3.4mo c6.jz.3.eg0 c7.jr.3.6r2 c9.jr.3.9ga ca.j1.3.1xg cb.ju.3.15o cc.jr.3.o42 cd.js.3.wsk ce.k8.3.3uw cf.jz.3.eg0 cg.k3.3.48s ch.js.3.3fsy ci.jt.3.rs cj.jw.3.rs ck.jt.3.2bc cl.js.3.1jk co.js.3.3uw cq.jr.3.10ng cr.jr.3.7ps cs.js.3.bko ct.ju.3.3uw cv.jz.3.cu8 cw.jr.3.1uyf cz.js.3.ga4 d1.jr.3.249u d2.jx.3.1xg d3.j1.3.1xg d4.jr.3.crd d5.jr.3.nmp d6.k7.3.6k4 d7.k3.3.4h4 d8.ju.3.jag da.k5.3.6ln dc.jx.3.1xg dd.k3.3.dw de.ju.3.15o di.ju.3.ffk dj.k2.3.rs dk.k1.3.uk dl.jw.3.rs dr.jt.3.dw ds.k5.3.2b0 dz.ju.3.yq0 e1.k7.3.2es e4.jt.3.1nyc e5.k6.3.2bc eb.js.3.15o ef.jv.3.1jk em.k8.3.dw j1.1w.4.ffk j1.6x.4.ffk j1.2x.4.bko j1.64.4.b6s j2.2u.4.ffk j2.64.4.ffk j2.7k.4.bko j2.15.4.bko jr.23.4.1bu8 jr.f.4.1bu8 jr.4u.4.1bu8 jr.59.4.1bu8 js.32.4.1bu8 js.1w.4.1bu8 js.x.4.1bu8 js.53.4.18lk",
"jt.2u.4.ecr jt.78.4.awr jt.64.4.ad2 jt.5s.4.9pt ju.8.4.ffk ju.1b.4.ffk ju.3p.4.ffk ju.2j.4.ffk jw.1f.4.lfls jz.23.4.b6s jz.2.4.b6s jz.u.4.af0 jz.1f.4.a14 k1.4h.4.ffk k1.3t.4.den k1.2g.4.bko k1.s.4.af0 k5.24.4.ens k5.3t.4.di4 k5.23.4.asw k5.11.4.asw k7.2a.4.a5j k7.5p.4.6dt k7.3i.4.3oz k7.4u.4.3of 92.jz.5.1 95.k5.5.1 9t.k1.5.1 q3.a.6.137gx q3.1s.6.z00y q3.54.6.x6wy q4.57.6.73h6 q4.c.6.6nea q4.5l.6.11ji q5.n.6.1c84 q7.25.6.pgo db.q7.7.1 f1.q6.7.1 8k.gu.8.2iks 8k.gn.8.24f2 8l.hx.8.4lw8 8l.fy.8.42bv 8m.i1.8.81co 8m.ga.8.5km8 8n.hz.8.aadc 8n.g8.8.a5vb 8o.fp.8.4r0r 8o.fv.8.48ia 8p.gm.8.c4ll 8q.gj.8.4i1c 8q.g0.8.3a6n 8r.ga.8.7ohp 8r.g3.8.39o4 8s.fv.8.4e6g 8s.gq.8.2wxs 8t.i0.8.1web 8t.fp.8.1ja3 8u.gl.8.6ac5 8u.ga.8.57r9 8v.hh.8.33gc 8v.h2.8.2qdo 8w.gm.8.c4ll 8w.i2.8.5fh1 8x.ge.8.28qr 8x.fr.8.20ni 8y.gf.8.53n4 8y.gd.8.4ozc 8z.hh.8.2gqg 90.fr.8.20ni 90.h8.8.1321 91.gq.8.8uac 91.hs.8.6z5o 92.i4.8.3k7r 92.fv.8.2v9k 93.h3.8.38h4 93.gq.8.314l 95.hm.8.44j8 95.h1.8.3e65 97.gf.8.53n4 97.gd.8.4ozc"
].join(" ");
const EA3 = [
"98.gr.8.2hfz 98.hx.8.1y8m 99.fx.8.p2s 99.gu.8.557 9a.gu.8.3lmo 9a.gn.8.1eup 9b.hh.8.33gc 9b.h2.8.2qdo 9c.hs.8.9i2t 9c.ga.8.7e7c 9d.g7.8.2i42 9d.hx.8.255s 9e.i4.8.40b4 9e.hx.8.3rgc 9f.hh.8.33gc 9f.h2.8.2qdo 9i.hg.8.5w6w 9i.g6.8.4w6l 9j.fv.8.48ia 9j.ga.8.1bu8 9k.ga.8.5sc0 9l.gd.8.2j5u 9m.gf.8.41u0 9m.gu.8.3tcg 9n.gu.8.zhs 9n.hn.8.tkt 9o.g6.8.33a6 9o.gr.8.2hfz 9q.gq.8.8uac 9q.gn.8.3fgg 9r.i0.8.7xhs 9r.fy.8.4dwj 9s.fv.8.tqp 9t.hh.8.3p0d 9t.fz.8.2412 9u.i4.8.2h0d 9u.fp.8.kxz 9v.fr.8.20ni 9v.h8.8.1321 9w.gv.8.4dnx 9w.hz.8.48e4 9x.g7.8.2ve8 9x.ge.8.2jkb 9y.i1.8.bn8l 9y.hs.8.78f0 9z.gs.8.7s3c 9z.fq.8.7023 a0.hw.8.39ng a0.ge.8.28qr a1.gf.8.41u0 a1.gu.8.3tcg a3.go.8.1aao a6.gu.8.2iks a6.gh.8.2g6m a7.gq.8.77rv a7.ft.8.59xb a9.hx.8.6c9l a9.gn.8.5zen aa.gd.8.3x2a aa.gr.8.3n68 ac.gy.8.5zbc ac.fw.8.36pn ad.fp.8.432z ad.hh.8.33gc ae.hu.8.2bjy ae.gv.8.1ezb af.fr.8.1002 af.g6.8.rqg ag.h2.8.2wt5 ai.g1.8.bko aj.hs.8.601s aj.g0.8.2u9w ak.hn.8.3dmz ak.fv.8.2g88 al.gd.8.42ls al.h3.8.13bc am.he.8.7ux7 am.i5.8.7i28 an.gd.8.42ls an.h3.8.33by",
"ao.h5.8.7i28 ao.h9.8.6uww ap.fv.8.4e6g ap.gq.8.2wxs ar.gs.8.4fa5 ar.i0.8.3vpr as.h9.8.2x4y as.i1.8.2r19 at.hx.8.4lw8 at.gw.8.4i1c au.gr.8.3674 av.gh.8.300w av.ga.8.25ya aw.hd.8.892g aw.hx.8.255s ay.g3.8.39o4 ay.g7.8.177k az.ga.8.7tmw az.fy.8.3udh b0.gf.8.41u0 b0.gu.8.3tcg b1.gp.8.1sat b2.hv.8.uv4 b3.hd.8.g2pc b3.gw.8.97sg b5.fq.8.3lmo b5.h3.8.3g6w b6.gy.8.5zbc b6.fw.8.kkr b7.hg.8.4l4g b7.fu.8.456d b8.h3.8.3g6w b8.hx.8.2p02 b9.g6.8.33a6 b9.gw.8.2pkn ba.h0.8.4lw8 bb.ge.8.28qr bb.fr.8.20ni bc.gj.8.4i1c bc.g0.8.3a6n bd.fv.8.48ia bd.hn.8.3dmz bf.g6.8.2p80 bf.hi.8.20lr bg.i4.8.2nhi bg.fx.8.hd0 bh.hs.8.6fhc bi.gf.8.5jl7 bi.hg.8.190d bj.gn.8.24f2 bj.hh.8.1pp6 bk.g3.8.39o4 bk.g7.8.177k bl.fy.8.4dwj bl.gv.8.2v2b bm.gq.8.2dz9 bm.fu.8.1sxz bn.gj.8.116q bo.gn.8.3563 bo.hg.8.11ug bp.hl.8.3udh bp.hh.8.3p0d br.h5.8.57i0 br.hx.8.3rsw bs.i4.8.2nhi bs.gu.8.2a12 bt.g0.8.4a8x bt.ht.8.1lvc bu.gv.8.255s bu.i1.8.1aao bv.g6.8.33a6 bv.gr.8.2hfz bw.hw.8.2d8s bw.fr.8.20ni bx.ht.8.7bmr bx.fv.8.39q3 c0.gn.8.5cwg c0.hx.8.4jys c1.i4.8.2nhi c1.fv.8.cuz",
"c2.hg.8.1vf9 c2.gj.8.11al c3.g3.8.9n80 c3.h3.8.72mo c4.hw.8.31xo c4.fr.8.20ni c5.fq.8.40oc c5.gn.8.1y7u c6.fv.8.48ia c6.hv.8.3785 c7.hl.8.2qib c7.hh.8.1x2s c8.fy.8.4dwj c8.hu.8.37ym c9.i1.8.bn8l c9.hs.8.6l9o ca.fr.8.20ni ca.h8.8.1321 cb.hh.8.462s cb.gd.8.20at cc.hk.8.8qat cd.hg.8.23m8 cd.go.8.1aao ce.hd.8.5ln9 ce.gn.8.43w3 cf.hn.8.111c cf.i5.8.5if cg.hg.8.1vf9 cg.gc.8.w5f ch.hx.8.2wfx ch.g7.8.2aaz cj.gu.8.2a12 cj.h8.8.27uc ck.fq.8.3lmo ck.hh.8.37qo cl.gr.8.2hfz cl.hx.8.1y8m cm.fq.8.3lmo cm.h3.8.3g6w cn.fy.8.155h cn.i5.8.kkr co.g1.8.35t8 cp.ga.8.1zc7 cp.hp.8.1tqm cq.ga.8.2w60 cq.gl.8.2r0t cr.ft.8.5w6w cs.g7.8.2i42 cs.gl.8.244e cv.fp.8.4r0r cv.fv.8.40si cw.ft.8.29sg cw.hp.8.1j45 cy.fr.8.3ts3n cz.hp.8.6idu cz.hd.8.3i11 d3.h9.8.8ezf d4.hs.8.437a d4.g3.8.2oq5 d5.gw.8.30xf d5.hx.8.2azg da.gj.8.13lx dd.gu.8.2tuo dd.gf.8.2tuo de.g6.8.4abk de.hg.8.3uw0 df.ga.8.ffk do.i4.8.3dww do.gp.8.2w60 e1.hb.8.1xg0 em.gn.8.4eq f1.g1.8.47ai fp.pl.9.8 fp.pp.9.d fr.p2.9.4 fr.p3.9.9 fr.p5.9.4 fr.pa.9.8 fr.pe.9.4 fr.ps.9.4",
"fr.pu.9.b fs.pd.9.2 ft.pk.9.2 fy.p2.9.a fy.p3.9.f fy.p4.9.f fy.p5.9.c fy.p7.9.a fy.p9.9.a fy.pa.9.f fy.pb.9.c fy.pc.9.b fy.pd.9.6 fy.pe.9.7 fy.pg.9.9 fy.ph.9.g fy.pk.9.8 fy.pm.9.3 fy.pn.9.8 g1.pd.9.3 g2.pi.9.4 g3.p1.9.p g3.p9.9.4 g6.pf.9.2 ga.p1.9.s ga.p9.9.6 ga.pr.9.4 ga.pt.9.5 gd.pb.9.5 gd.pr.9.4 gj.p6.9.7 gk.p6.9.7 gk.pi.9.4 gk.pj.9.7 gk.pm.9.5 gn.p2.9.6 gn.p4.9.5 gn.p5.9.6 gn.p7.9.6 gn.p9.9.5 gn.pb.9.7 gn.pc.9.6 gn.pd.9.4 gn.pe.9.4 gn.pg.9.6 gn.pj.9.7 gn.pk.9.4 gn.pn.9.3 gn.pu.9.7 gt.p8.9.8 gt.pb.9.5 gt.pc.9.4 gt.pg.9.5 gt.ph.9.8 gt.pm.9.3 gt.pq.9.2 gt.pr.9.5 gv.ps.9.4 gw.pp.9.j gx.pk.9.2 gx.pn.9.3 gx.pq.9.2 gx.pt.9.3 gz.ph.9.6 gz.pn.9.6 h0.p6.9.6 h0.pi.9.4 h0.po.9.5 h3.p1.9.l h3.p8.9.6 h3.pc.9.5 h3.pg.9.4 h3.pi.9.6 h3.pl.9.g h3.pm.9.3 h3.pp.9.w h3.pq.9.2 h3.pr.9.4 h3.pt.9.5 h3.pu.9.5"
].join(" ");
const EA4 = [
"h5.pf.9.2 h5.po.9.8 h8.p2.9.4 h8.p3.9.9 h8.p5.9.4 h8.pa.9.8 ha.po.9.5 ha.pt.9.3 hd.pq.9.2 he.pa.9.7 he.ph.9.4 hf.ps.9.3 hg.p8.9.4 hh.p3.9.8 hh.p7.9.6 hh.pe.9.4 hi.p8.9.5 hk.p4.9.5 hn.p4.9.6 hn.pl.9.b hn.ps.9.6 hr.p1.9.m hr.p6.9.6 hr.pf.9.2 hr.pj.9.8 hs.pf.9.3 hx.pj.9.7 i0.pl.9.e i1.pu.9.6 i3.po.9.5 i4.pp.9.f i5.p7.9.5 fp.2f.a.8 fq.6z.a.4 fr.4b.a.7 fs.h.a.d ft.2r.a.4 fu.2k.a.4 fv.2k.a.5 fw.6s.a.e fx.b.a.4 fy.9.a.6 fz.m.a.3 g0.69.a.4 g1.37.a.8 g2.9.a.6 g3.3o.a.4 g4.x.a.6 g5.x.a.j g6.y.a.5 g7.t.a.4 g8.2k.a.2 g9.x.a.i ga.9.a.4 gb.9.a.4 gc.1m.a.5 gd.4d.a.4 ge.1j.a.4 gf.52.a.5 gg.66.a.4 gh.4d.a.4 gi.5e.a.c gj.3o.a.4 gk.t.a.8 gl.52.a.9 gm.y.a.4 gn.9.a.6 go.1t.a.4 gp.g.a.2 gq.1j.a.5 gr.q.a.2 gs.7s.a.3 gt.k.a.e gu.9.a.6 gv.55.a.c gw.9.a.4 gx.v.a.b gy.5h.a.2 gz.x.a.d h0.7e.a.7",
"h1.71.a.9 h2.1.a.2 h3.1y.a.6 h4.19.a.5 h5.9.a.8 h6.7s.a.2 h7.m.a.5 h8.3o.a.3 h9.4r.a.3 ha.a.a.4 hb.68.a.5 hc.2s.a.6 hd.9.a.3 he.6.a.2 hf.d.a.9 hg.1j.a.4 hh.1n.a.5 hi.5r.a.4 hj.x.a.5 hk.1t.a.6 hl.1x.a.2 hm.41.a.3 hn.2f.a.8 ho.9.a.4 hp.1t.a.2 hq.p.a.6 hr.h.a.8 hs.2s.a.3 ht.4r.a.2 hu.z.a.3 hv.p.a.3 hw.q.a.3 hx.t.a.6 hy.5d.a.8 hz.4q.a.2 i0.7s.a.3 i1.9.a.6 i2.4r.a.4 i3.1m.a.3 i4.10.a.2 i5.9.a.3 i6.11.a.b fp.n8.b.13 fq.nb.b.14 fr.n8.b.2i fs.n8.b.i ft.ng.b.21 fu.ne.b.m fv.n9.b.24 fw.n8.b.1d fx.n8.b.f fy.n8.b.2n fz.n8.b.v g0.n9.b.22 g1.ne.b.e g2.n9.b.19 g3.nc.b.10 g4.n9.b.15 g5.n8.b.h g6.n9.b.2t g7.n9.b.3b g8.n8.b.t g9.n8.b.3 ga.n8.b.14 gb.nb.b.u gc.nk.b.s gd.n8.b.19 ge.n8.b.q gf.n8.b.15 gg.n8.b.1g gh.nd.b.9 gi.n8.b.c gj.nj.b.t gk.n9.b.21 gl.n9.b.3u gm.nc.b.x gn.na.b.2f go.n9.b.n gp.n8.b.18 gq.nc.b.2d",
"gr.n9.b.2c gs.n8.b.1a gt.n9.b.1s gu.nc.b.1c gv.nb.b.1e gw.n9.b.13 gx.nh.b.f gy.n8.b.5 gz.n8.b.d h0.nb.b.f h1.n8.b.s h2.np.b.f h3.n8.b.f h4.n8.b.1h h5.n9.b.1u h6.n8.b.d h7.n8.b.17 h8.nd.b.17 h9.n9.b.1m ha.n8.b.18 hb.nf.b.f hc.n9.b.28 hd.n9.b.1v he.n8.b.2c hf.n8.b.y hg.n9.b.21 hh.n8.b.29 hi.n8.b.g hj.n8.b.1r hk.n8.b.15 hl.nc.b.m hm.n8.b.14 hn.nc.b.1e ho.n8.b.1m hp.n9.b.18 hq.nd.b.c hr.nb.b.1r hs.n8.b.1k ht.n9.b.r hu.nb.b.c hv.ne.b.m hw.n8.b.w hx.n9.b.2m hy.n8.b.2n hz.no.b.k i0.n8.b.1n i1.nc.b.33 i2.nf.b.15 i3.n8.b.k i4.n9.b.1z i5.nb.b.1p i6.nk.b.f p1.1t.c.1 p2.3o.c.1 p3.3o.c.1 p4.b.c.1 p5.b.c.1 p6.9.c.1 p7.3o.c.1 p8.1i.c.1 p9.3o.c.1 pa.26.c.1 pb.6.c.1 pc.6.c.1 pd.6.c.1 pe.26.c.1 pf.9.c.1 pg.42.c.1 ph.6.c.1 pi.1b.c.1 pj.1t.c.1 pl.l.c.1 pm.9.c.1 po.9.c.1 pp.y.c.1 pq.2o.c.1 pr.f.c.1 ps.2f.c.1 pt.2o.c.1 pu.13.c.1",
"p1.o2.d.1 p2.o7.d.1 p2.nr.d.1 p2.ns.d.1 p2.o2.d.1 p2.o3.d.1 p2.nx.d.1 p2.o4.d.1 p2.nt.d.1 p2.ny.d.1 p2.o0.d.1 p2.nq.d.1 p2.oa.d.1 p2.o1.d.1 p2.ob.d.1 p2.nz.d.1 p3.o7.d.1 p3.nu.d.1 p3.nr.d.1 p3.ns.d.1 p3.nv.d.1 p3.o2.d.1 p3.o3.d.1 p3.nw.d.1 p3.nx.d.1 p3.ot.d.1 p3.o4.d.1 p3.nt.d.1 p3.ny.d.1 p3.o0.d.1 p3.nq.d.1 p3.oa.d.1 p3.o1.d.1 p3.ob.d.1 p3.nz.d.1 p4.o8.d.1 p5.o8.d.1 p6.nr.d.1 p6.o2.d.1 p7.o7.d.1 p7.ns.d.1 p7.o2.d.1 p7.o3.d.1 p7.nw.d.1 p7.nx.d.1 p7.ot.d.1 p7.o4.d.1 p7.nt.d.1 p7.ny.d.1 p7.o0.d.1 p7.nq.d.1 p7.oa.d.1 p7.o1.d.1 p7.ob.d.1 p7.nz.d.1 p8.nr.d.1 p9.o7.d.1 p9.nu.d.1 p9.nr.d.1 p9.ns.d.1 p9.nv.d.1 p9.o2.d.1 p9.o3.d.1 p9.nw.d.1 p9.nx.d.1 p9.ot.d.1 p9.o4.d.1 p9.nt.d.1 p9.ny.d.1 p9.o0.d.1 p9.nq.d.1 p9.oa.d.1 p9.o1.d.1 p9.ob.d.1 p9.nz.d.1 pa.o8.d.1 pb.nr.d.1 pc.nr.d.1 pd.nr.d.1 pe.o8.d.1",
"pf.nr.d.1 pf.o2.d.1 pg.o5.d.1 ph.nr.d.1 pi.o3.d.1 pi.ny.d.1 pj.o2.d.1 pk.o5.d.1 pl.or.d.1 pl.nz.d.1 pm.nr.d.1 pm.o2.d.1 pm.nz.d.1 pn.o5.d.1 po.nr.d.1 po.o2.d.1 pp.nt.d.1 pp.nz.d.1 pq.nr.d.1 pr.o5.d.1 ps.nq.d.1 pt.nr.d.1 pu.nr.d.1 8m.4a.e.1.1 8o.5e.e.1.1 8p.43.e.1 8p.41.e.1.1 8p.4s.e.1.1 8q.x.e.1 8q.6p.e.1 8r.6p.e.1 8r.6t.e.1.1 8s.2h.e.1 8t.3l.e.1 8v.3e.e.1 8w.1q.e.1.1 8y.u.e.1 8z.i.e.1 90.2.e.1.1 91.2g.e.1 91.4a.e.1.1 91.79.e.1.1 93.4j.e.1 97.u.e.1 9c.7m.e.1 9c.7r.e.1 9d.1e.e.1 9d.1q.e.1.1 9g.7r.e.1 9h.3s.e.1 9i.1f.e.1.1 9n.2d.e.1.1 9o.7r.e.1 9o.1q.e.1.1 9o.6k.e.1.1 9p.4e.e.1 9p.2d.e.1 9r.1g.e.1"
].join(" ");
const EB0 = [
"9s.u.e.1 9s.6o.e.1 9u.2.e.1 9u.18.e.1 9u.k.e.1 9v.3g.e.1 9y.0.e.1 a2.1n.e.1 a2.7j.e.1 a3.1z.e.1 a4.b.e.1.1 a5.4b.e.1 a5.47.e.1 a6.5t.e.1.1 a7.w.e.1 a8.2.e.1.1 a9.3u.e.1 ab.56.e.1 ad.6i.e.1.1 af.32.e.1 af.52.e.1 af.7y.e.1 aj.1n.e.1 al.i.e.1 ao.5r.e.1.1 ao.4.e.1.1 ao.5e.e.1.1 au.0.e.1 av.0.e.1 ay.34.e.1 ay.6p.e.1 ay.66.e.1.1 az.1j.e.1 b1.n.e.1 b1.3u.e.1 b9.6.e.1 bb.3h.e.1.1 bc.0.e.1 be.6p.e.1 bg.o.e.1 bj.5g.e.1 bk.6t.e.1.1 bk.6p.e.1.1 bm.p.e.1 bn.5e.e.1 bo.1o.e.1.1 bp.j.e.1.1 bu.1f.e.1 bw.2d.e.1 c0.6p.e.1 c2.2o.e.1 c4.1o.e.1 c5.6i.e.1.1 c7.1n.e.1 cb.4s.e.1 cc.55.e.1 ce.4.e.1 ck.1l.e.1 co.11.e.1 cp.7g.e.1 cq.42.e.1 cs.47.e.1 ct.0.e.1.1 ct.1t.e.1.1 cv.1n.e.1 cw.b.e.1 cx.60.e.1 cx.37.e.1 cx.e.e.1 d1.b.e.1 d5.z.e.1.1 de.5x.e.1 df.g.e.1 df.42.e.1 dg.1i.e.1 dj.47.e.1 dk.3.e.1 dk.80.e.1 dk.3y.e.1.1 dv.1p.e.1",
"e1.4k.e.1 ed.f.e.1 eu.x.e.1.1 8w.nu.f.1.1 8x.nr.f.1 8y.nt.f.1 97.nt.f.2 9e.nt.f.2 9i.nz.f.1 9j.or.f.1.1 9j.o0.f.1 9u.ob.f.2 a2.nu.f.2 ac.or.f.1.1 af.nz.f.1 ak.o3.f.1 am.nz.f.2 an.nz.f.2 as.oa.f.1 at.nz.f.1 b5.nv.f.1 b9.nz.f.2 bl.nr.f.1 bv.o2.f.1 bw.nz.f.1 c0.ns.f.2 ck.nt.f.2 cr.o5.f.1 cv.nz.f.2 d6.nt.f.1 dj.nr.f.2 dj.o5.f.1.1 e0.ny.f.1 e4.o2.f.2 eg.o2.f.1.1 8r.nf.g.1 90.n9.g.2 90.n8.g.2 9a.n8.g.1 9j.nn.g.3 a0.ne.g.1 a7.n8.g.1 ae.ni.g.2 aj.n8.g.1 aj.n9.g.1 b7.nf.g.3 bk.nf.g.2 br.n8.g.1 c2.nn.g.2 cz.n9.g.2 df.n8.g.2 e1.n9.g.1 eg.nk.g.8 fo.na.g.2 m4.mw.h.1.1 m4.n2.h.1.1 m4.my.h.1.1 m4.mt.h.1.1 m4.mr.h.1.1 m5.mr.h.1.1 m6.ms.h.1.1 m7.mv.h.1.1 m7.n3.h.1.1 m8.mu.h.1.1 m9.n0.h.1.1 m9.n2.h.1.1 m9.mt.h.1.1 ma.ms.h.1.1 mb.mt.h.1.1 mc.mz.h.1.1 md.mt.h.1.1 me.mt.h.1.1 mf.n1.h.1.1 mg.mx.h.1.1 mh.mr.h.1.1 mi.mr.h.1.1 mj.n6.h.2.1 mk.n6.h.2.1 ml.my.h.1.1 mm.my.h.1.1",
"mn.mw.h.1.1 mo.n4.h.1.1 mp.n7.h.1.1 mq.n0.h.1.1 mr.9s.i.1 mr.9u.i.1 mr.c6.i.1 mr.9l.i.2 mr.9j.i.2 mr.8t.i.1 mr.8o.i.1 mr.cf.i.1 mr.bd.i.3 mr.b1.i.1.1 mr.92.i.1 mr.ak.i.1 mt.9d.i.2 mt.d1.i.1 mt.cw.i.2 mw.cq.i.1 mw.8m.i.1 mw.bp.i.1 my.9a.i.2 my.8k.i.4.1 my.ah.i.1.1 n0.a2.i.2.1 n3.bq.i.1 n5.95.i.1 n5.a4.i.1 n5.da.i.1 n5.9k.i.1.1 n5.ds.i.2 mr.3u.j.7 mr.3.j.7 mr.18.j.7 mr.10.j.7 mr.i.j.7 mr.65.j.7 ms.7u.j.6 ms.6w.j.5 ms.2.j.5 ms.8a.j.5 ms.37.j.5 ms.m.j.5 mt.e.j.7 mt.2t.j.7 mt.4c.j.7 mt.v.j.7 mt.48.j.6 mt.2.j.6 mu.h.j.5 mu.3u.j.3 mu.1p.j.1 mu.2b.j.6.1 mu.22.j.5.1 mu.n.j.5.1 mv.28.j.6 mv.3z.j.5 mv.62.j.5 mv.6a.j.4 mv.5z.j.4 mv.1k.j.4 mw.p.j.8 mw.6e.j.8 mw.4o.j.8 mw.2z.j.8 mw.18.j.7 mw.3c.j.7 mx.3.j.5 mx.2i.j.5 mx.72.j.5 mx.4w.j.5 mx.4s.j.5 mx.1.j.5 my.3u.j.6 my.1d.j.6 my.6s.j.4 my.p.j.4 my.4b.j.4 my.63.j.4",
"mz.4y.j.6 mz.3s.j.6 mz.1k.j.6 mz.k.j.6 mz.62.j.6 mz.7o.j.6 n0.18.j.5 n0.3v.j.5 n0.3i.j.4 n0.3.j.4 n0.16.j.4 n0.4c.j.4 n1.15.j.2 n1.k.j.2 n1.5.j.2 n1.2k.j.2 n1.51.j.2 n1.3k.j.2 n2.6w.j.5 n2.69.j.5 n2.2e.j.4 n2.1j.j.4 n2.4h.j.3 n2.1k.j.3 n3.2j.j.6 n3.5s.j.6 n3.3z.j.6 n3.1d.j.6 n3.62.j.5 n3.48.j.5 n4.3z.j.5 n4.63.j.5 n4.2t.j.5 n4.v.j.4 n4.h.j.4 n4.6p.j.4 n5.28.j.7 n5.4c.j.5 n5.2p.j.5 n5.66.j.5 n5.7.j.4 n5.k.j.4 n6.r.j.3 n6.g.j.2 n6.79.j.2 n6.3f.j.2 n6.2.j.2 n6.10.j.2 n7.3v.j.5 n7.6s.j.4 n7.43.j.4 n7.b.j.4 n7.7n.j.4 n7.q.j.3 mr.53.k.e2y mr.3t.k.chl mr.4h.k.c5i mr.35.k.ayp ms.7c.k.rs mt.7e.k.g7c mt.2t.k.a14 mt.59.k.83o.1 mt.v.k.6r2.1 mu.79.k.4mo mu.1p.k.1jk mu.3f.k.rs mu.2.k.rs mw.4h.k.gs6 mw.l.k.gqs mw.3t.k.fwx mw.s.k.db6 mx.72.k.15o mx.2t.k.dw.1 mx.5o.k.6y mx.1m.k.6y.1 my.2g.k.lzo my.u.k.dqg my.4u.k.b6s my.9.k.8hk n0.16.k.8xa"
].join(" ");
const EB1 = [
"n0.9.k.3h0 n0.1s.k.2jo n0.6u.k.20h n1.w.k.rs.1 n2.1f.k.1ggw n2.1y.k.11i0 n2.u.k.vmw n2.11.k.lke n3.1.k.4tm n3.5h.k.2w6 n3.l.k.2p8 n3.5y.k.2p8 n4.u.k.8rc n4.5.k.3a2 n4.55.k.2p8 n4.13.k.2bc.1 n5.7.k.93s n5.9.k.5za n5.y.k.48s.1 n5.4e.k.48s n6.3.k.15o n6.4b.k.6y n6.45.k.2s n7.4p.k.334.1 n7.4r.k.2bc.1 n7.2g.k.1xg.1 n7.53.k.1xg.1 i9.35.l.nw8b6 i9.4u.l.lycaf i9.5.l.4byum i9.k.l.1si4b i9.6b.l.1eb62 ia.4u.l.4j9oc ib.35.l.7kjrm ib.1a.l.7iab4 ib.4u.l.6p1o2 ib.2m.l.3g139 ic.1k.l.5zc2g ic.r.l.5z6nb ic.2w.l.wrxg ic.1s.l.dk14 ic.3t.l.azb9 id.r.l.1o69t id.3j.l.1gxfn ie.1c.l.690vj ie.4t.l.10y8m if.4v.l.7nor ih.81.l.1c5tx ij.15.l.1p40f ij.54.l.1cvq6 ij.77.l.16los ij.1d.l.158qd ij.19.l.12d5z ik.35.l.mhx in.57.l.1apwe in.39.l.lei3 io.1c.l.a8jox iv.a.l.jbod iw.v.l.1p9tq iw.3a.l.ndmm ix.3.l.w458 ix.4v.l.aef5 ix.k.l.6ajx iz.r.l.1q5jr j0.21.l.6doa5 j1.2w.l.d4jp j1.1w.l.7liz j1.c.l.3kvi j1.2x.l.2jzn i8.4u.m.1an8es i8.35.m.170wqq i8.1a.m.zvbo9 i8.4.m.jhn3y i8.2m.m.dxuf6 ia.6c.m.7u3wy ia.3j.m.7en55 ia.1w.m.6u73s ia.7k.m.3y2vb ib.1w.m.3pw90 id.4u.m.3iebn",
"id.1a.m.16wsy id.14.m.13dei if.r.m.97v8u if.a.m.780va if.5.m.2n5u7 if.t.m.ah3i ig.7k.m.3hja8 ig.85.m.29l1w ig.5l.m.17kvt ig.81.m.15yf5 ig.54.m.uzyd ih.29.m.2gsoc ih.28.m.1gisx ih.y.m.1gc1k ih.1b.m.1g6x6 ii.2m.m.j2gn0 ik.1k.m.6jfm2 ik.a.m.62ssm il.4u.m.8a8oo il.35.m.1wfrz il.3.m.1urpt im.4u.m.5nm6b im.q.m.3jw5a im.7x.m.20cxb im.3.m.go0 im.23.m.7ps in.2c.m.1cu5b in.4u.m.13ipx in.3.m.y5o3 ip.3.m.9krqd iq.1a.m.69g20 iq.2m.m.3azy4 ir.23.m.9fvng is.5o.m.1nm0q is.4k.m.16f35 is.7.m.11q9y is.2i.m.rhbm is.8.m.leka it.c.m.9d3wx iu.q.m.8rqpy iv.4u.m.1hnua iv.35.m.w6qm iv.v.m.ii62 iv.80.m.iatr iw.54.m.3jzyf iw.78.m.15vey iw.5l.m.mjd6 ix.5l.m.h1hv ix.3j.m.9rua iy.59.m.4ks8e iy.q.m.277pf iy.2c.m.itox iz.1b.m.r9v8 iz.4m.m.hjvq iz.3p.m.gxvx iz.2m.m.8w55 j1.6.m.3n1m j2.73.m.8164u j2.o.m.80r5d j2.8.m.4z52z j2.80.m.4ogxt j2.1b.m.4e8hr 8l.j1.n.9n8 8m.j2.n.334 8y.j1.n.2bc 91.j2.n.5sc 96.j1.n.1cm 9g.j1.n.15o 9i.j1.n.15o.1 9k.j1.n.15o 9v.j1.n.1xg 9z.j1.n.bko a5.j2.n.rs a8.j2.n.tx.2 a9.j2.n.2cvk ac.j1.n.15o ag.j1.n.bko b1.j1.n.6y b6.j1.n.2bc b7.j1.n.ku.2",
"bo.j1.n.c2q bt.j1.n.dw ca.j1.n.1xg ci.j1.n.6y cs.j1.n.dw d3.j1.n.1xg fp.jb.o.4618g fp.ja.o.4gr1c fq.j3.o.d5ogw fq.jb.o.39vts fq.ja.o.qsi8 fr.jb.o.g2pc fs.jf.o.x50t fs.j2.o.6fhc fs.in.o.4abk fu.jb.o.7i28 fu.ja.o.37qo fx.ja.o.lfls fz.jb.o.3r14 fz.j2.o.3r14 fz.jd.o.3r14 fz.ja.o.3r14 g0.jb.o.sedk g1.id.o.13pinl g1.jj.o.rzo0 g2.jd.o.bsds g3.j2.o.4abk g4.j9.o.48lsq g5.ji.o.255s g5.in.o.12kw g9.j2.o.1hmz7 g9.jd.o.16v7k g9.je.o.16v7k g9.ji.o.nkrk g9.in.o.12kw ga.ja.o.5fkw8 ga.jb.o.5ads4 ga.j8.o.lfls ga.jc.o.5cwg ga.ix.o.uv4 gc.ja.o.255s gg.j4.o.9m6g2 gg.jg.o.tgyg gi.in.o.2og8 gk.jb.o.lfls go.j2.o.hd0 gp.ij.o.1jo123 gp.i9.o.1hl0g gp.ic.o.1hl0g gp.jk.o.lfls gp.j2.o.w5eo gp.ja.o.w5eo gp.jd.o.w5eo gp.jb.o.lfls gv.ja.o.9n80 gx.ie.o.oersw gz.jh.o.rv34 h6.j6.o.5ycte h8.j8.o.lfls h9.j7.o.5yc1s h9.j8.o.4rgu8 h9.jb.o.3iggw h9.ja.o.3vik6 h9.jc.o.2dqf4 hi.j5.o.ctp2h ho.iv.o.h6cly hp.j8.o.lfls ht.j8.o.lfls ht.jb.o.37qo ht.ja.o.12kw fp.jb.p.4618g fp.ja.p.4gr1c fq.j3.p.d5ogw fq.jb.p.39vts fq.ja.p.qsi8 fr.jb.p.g2pc fu.jb.p.7i28 fx.ja.p.lfls g1.id.p.13pinl g1.jj.p.rzm7",
"g2.jd.p.bsds g4.j9.p.48lsq g9.j2.p.1hmz7 g9.jd.p.16v7k g9.je.p.16v7k g9.ji.p.nkrk gg.j4.p.9m52h gg.jg.p.tgyg gk.jb.p.lfls gv.ja.p.9n80 gx.ie.p.oersw gz.jh.p.rv34 h6.j6.p.5ycte hi.j5.p.ctnvy ho.iv.p.h6cly hp.j8.p.lfls k9.jk.p.4f0rzn kc.jl.p.1thojk ke.j2.p.2btkr3 kf.is.p.5n2sh kf.jk.p.1satc kf.j2.p.13ngw kf.jd.p.qsi8 kg.ib.p.ujjc0 kh.jp.p.4ki2g kh.jk.p.4618g kh.j2.p.16v7k kh.id.p.15smo kj.ja.p.1rat1c kk.jb.p.1rvu6m kl.in.p.rvu0b ks.jn.p.e2oqo ks.jq.p.3s3ow ku.jp.p.apsw kv.jo.p.66par kw.jm.p.s3lps kx.is.p.42ths kx.ja.p.2z60w kx.jc.p.lfls kx.j7.p.lfls ky.iz.p.1satc ky.is.p.b93c g1.k9.q.2dqf4 g1.kh.q.17ei0 g1.l1.q.lfls0 k9.kf.q.xuhqo k9.kd.q.45qin4 k9.l2.q.kct68 k9.la.q.bgle8 k9.lb.q.9z0ds k9.ld.q.94czk k9.li.q.83g3a kc.ko.q.572e9s ke.kh.q.lm19c ke.l0.q.mx6sg kf.kh.q.x5ue8 kf.g1.q.70tuo kf.kx.q.41qww kf.kv.q.lfls kf.ho.q.lfls kf.lf.q.8c2gw kg.km.q.201g74 kg.l9.q.dkolc kh.g1.q.3qte8 kh.kl.q.3klmo kh.ky.q.25dhs kh.ke.q.1satc kh.kf.q.lfls kh.lg.q.8aw14 kk.l4.q.gjf6o kl.l5.q.ft240 kl.l7.q.dzops kn.l3.q.j2l2v kn.l8.q.ds63f ko.kh.q.5cwg0 ko.fw.q.3b64g ko.k9.q.1satc ko.kf.q.230m8 ko.kx.q.lfls ko.lc.q.9qqt1"
].join(" ");
const EB2 = [
"kt.le.q.8i6dk ku.k9.q.3vbfk ku.kh.q.16v7k ku.kf.q.lfls kv.k9.q.tro8w kx.kf.q.35etg kx.ky.q.ztq4 fq.lh.r.83pqi g1.id.r.lfls0 gx.ie.r.evu4g k9.jk.r.45qin4 ke.j2.r.mx6sg kg.ib.r.dkolc kj.ja.r.yrpq8 kk.l4.r.gjf6o kl.in.r.ft240 ks.jn.r.e2kvs kv.jo.r.62mdc kz.l6.r.e8tft ft.ka.s.egu0 ft.kb.s.b9v4 fv.ka.s.g6k8 fv.ki.s.boiw fy.ka.s.12x8g fy.kb.s.lyw8 fz.kb.s.u26c fz.kq.s.giwo fz.kp.s.aqyk g0.kb.s.e1eg g3.ka.s.avl8 g6.kb.s.1j6vs g6.ka.s.1j6vs g6.ki.s.i22s g6.kp.s.bsqu g6.kq.s.bsds g7.ka.s.lnbk g7.kb.s.eewk ga.kp.s.1gifk ga.kb.s.1frfc ga.ki.s.1f4xf ga.ka.s.yspa ga.kr.s.nshc ga.kq.s.ji5s gd.ka.s.cn8w ge.ka.s.boiw gf.ka.s.b93c gf.ki.s.b93c gp.ka.s.ew9k gp.kp.s.b58g gr.kb.s.23jwo gr.ka.s.1jaqo gr.ki.s.c3yg h9.kb.s.1fjpk h9.ki.s.qsi8 h9.kr.s.nkrk h9.ka.s.jg8c hg.ka.s.f3zc hh.ka.s.sk5w hh.kb.s.hud0 8u.m2.t.1 90.m1.t.1 a8.m3.t.1 cy.fr.t.1 dh.lv.t.1 du.lw.t.1 e8.ly.t.1 ea.lu.t.1 ec.ls.t.1 eh.ly.t.1 ej.lx.t.1 ev.lz.t.1 f0.m0.t.1 f1.g1.t.1 fe.lt.t.1 fz.gf.u.1 g0.ge.u.1 g7.hs.u.1 ge.hs.u.1 gn.g7.u.1 gn.gd.u.1",
"gw.hg.u.1 hw.i4.u.1 hx.gn.u.1 hx.gj.u.1 hx.hk.u.1 i1.hk.u.1 i1.gj.u.1 0.oz.v.1 1.nv.v.1 2.o6.v.1 4.o5.v.1 7.ny.v.1 9.nr.v.1 b.o8.v.1 b.oi.v.1 b.oy.v.1 f.oo.v.1 h.of.v.1 l.ow.v.1 l.nz.v.1 m.oc.v.1 n.oi.v.1 p.p0.v.1 w.oi.v.1 x.om.v.1 11.oj.v.1 12.nt.v.1 19.ov.v.1 19.ox.v.1 19.ot.v.1 1j.on.v.1 1l.nt.v.1 1n.oi.v.1 1o.oe.v.1 1p.os.v.1 1t.o2.v.1 1y.oq.v.1 22.o6.v.1 26.o8.v.1 26.oi.v.1 29.ol.v.1 2b.nr.v.1 2d.o9.v.1 2d.ow.v.1 2f.nq.v.1 2h.om.v.1 2l.o9.v.1 2l.ow.v.1 2n.o4.v.1 2t.og.v.1 2v.or.v.1 2x.nu.v.1 2z.ou.v.1 34.ot.v.1 37.oj.v.1 38.og.v.1 3d.ou.v.1 3g.o5.v.1 3h.o1.v.1 3l.os.v.1 3o.ns.v.1 3q.ob.v.1 3u.nw.v.1 3w.ot.v.1 3x.ol.v.1 3y.oo.v.1 3y.oz.v.1 3y.oy.v.1 3z.nw.v.1 41.ny.v.1 42.op.v.1 42.ov.v.1 42.ox.v.1 44.ol.v.1 46.nr.v.1 4b.ok.v.1 4j.nz.v.1 4x.p0.v.1 52.oe.v.1 56.ns.v.1",
"58.op.v.1 58.ov.v.1 58.ox.v.1 5e.oh.v.1 5f.o3.v.1 5g.nq.v.1 5r.on.v.1 5t.nt.v.1 5y.nu.v.1 61.o0.v.1 65.o4.v.1 69.oh.v.1 6i.oq.v.1 6m.od.v.1 6o.nu.v.1 6p.oi.v.1 75.nx.v.1 7f.o2.v.1 7s.o3.v.1 82.oa.v.1 0.1y.w.r 0.2.w.1o 2.0.w.1a 3.3d.w.1l 4.38.w.1g 4.5z.w.q 8.1s.w.14 8.1e.w.11 8.5q.w.11 8.4y.w.x 8.1w.w.u 8.5j.w.t 8.47.w.o a.5i.w.1h f.52.w.p h.p.w.p n.10.w.1c o.6w.w.r p.0.w.v v.1s.w.1r v.2n.w.1d x.6s.w.1l x.5r.w.1h z.p.w.10 1p.2.w.1k 1s.v.w.22 1s.8.w.18 1s.28.w.w 1s.50.w.s 1s.2n.w.p 1y.0.w.p 25.69.w.r 25.0.w.q 28.1s.w.1c 2d.4b.w.2j 2d.x.w.27 2e.58.w.1q 2j.1s.w.p 2l.2t.w.24 2u.8.w.w 2z.6e.w.1j 36.2.w.1h 38.4.w.q 3d.3.w.1f 3r.0.w.t 3v.5r.w.1o 3y.5r.w.1i 3y.x.w.1c 42.6p.w.r 43.i.w.23 44.69.w.1a 44.0.w.u 4b.x.w.2z 4b.2d.w.1o 4b.3y.w.1e 4o.5e.w.2b 4o.6e.w.1k 4x.1y.w.12 52.69.w.17 52.x.w.1a",
"54.3p.w.z 54.4m.w.p 54.v.w.o 58.6s.w.26 58.x.w.21 58.6e.w.1u 58.4b.w.1j 5e.69.w.y 5e.6s.w.1k 5i.69.w.s 5j.8.w.x 5q.8.w.o 5r.x.w.2s 5r.5e.w.2c 5r.6s.w.1s 5r.4b.w.1r 5r.3y.w.1e 5r.52.w.1c 5z.38.w.1a 5z.52.w.w 5z.5e.w.u 5z.4b.w.r 5z.4.w.q 63.x.w.1s 63.4b.w.1p 63.6s.w.1l 67.69.w.x 69.5e.w.w 6e.5r.w.1j 6e.2z.w.1i 6e.x.w.1e 6e.5e.w.1c 6s.x.w.2h 6s.4b.w.1p 6s.5e.w.1k 6s.6e.w.1k 6s.5r.w.1h 6s.58.w.1g 6w.o.w.q 7f.8.w.o 9q.nv.x.1.2 ap.nw.x.1.2 cy.nq.x.1 cy.nt.x.1 ey.o6.x.1.2 f2.ot.x.1.2 f2.ob.x.1.2 f5.of.x.1.2 f7.ns.x.2.2 fp.nq.y.1.1 fq.nv.y.1.1 fr.nt.y.2.1 fs.nz.y.1.1 ft.nt.y.1.1 fu.nt.y.2.1 fv.nx.y.1.1 fw.o0.y.3.1 fx.nq.y.4.1 fy.o4.y.2.1 fz.nz.y.1.1 g0.nx.y.1.1 g2.o4.y.2.1 g4.of.y.1.1 g5.nx.y.1.1 g6.nz.y.1.1 gb.o4.y.2.1 gd.nt.y.2.1 ge.oq.y.1.1 gf.oi.y.1.1 gg.o3.y.2.1 gj.oq.y.1.1 gk.nx.y.2.1 gl.nt.y.1.1 gn.o1.y.1.1 gp.nu.y.1.1 gs.ob.y.1.1 gt.nx.y.1.1 gu.o6.y.4.1 gv.oe.y.1.1 gy.o2.y.1.1"
].join(" ");
const EB3 = [
"gz.oq.y.1.1 h0.nt.y.1.1 h1.oj.y.2.1 h2.nv.y.1.1 h3.o4.y.2.1 h4.nv.y.5.1 h5.nz.y.1.1 h6.oo.y.2.1 h7.nq.y.2.1 h8.o6.y.1.1 ha.oa.y.2.1 hb.nu.y.2.1 hc.ob.y.1.1 hf.nq.y.2.1 hj.nq.y.1.1 hl.nt.y.3.1 hm.oo.y.1.1 hq.o0.y.1.1 hr.o3.y.2.1 hs.nz.y.1.1 hy.nx.y.1.1 i0.o3.y.3.1 i1.oq.y.1.1 i2.nu.y.3.1 i3.nx.y.1.1 i4.of.y.1.1 i6.ny.y.2.1 i7.nt.y.1.1 1.pw.z.1.1 4.q2.z.1.1 5.pw.z.1.1 5.px.z.1.1 6.pz.z.1.1 6.px.z.1.1 7.pw.z.1.1 7.pz.z.1.1 8.px.z.1.1 8.q2.z.1.1 9.pw.z.1.1 9.px.z.1.1 a.q0.z.1.1 a.q2.z.1.1 c.pv.z.1.1 c.q2.z.1.1 e.px.z.1.1 e.q2.z.1.1 k.px.z.1.1 l.pw.z.1.1 l.pz.z.1.1 m.py.z.1.1 o.pz.z.1.1 o.q2.z.1.1 p.q2.z.1.1 r.q1.z.1.1 s.pw.z.1.1 s.pz.z.1.1 s.px.z.1.1 t.pw.z.1.1 t.pz.z.1.1 u.pw.z.1.1 u.pz.z.1.1 v.px.z.1.1 v.q2.z.1.1 w.px.z.1.1 y.px.z.1.1 y.q2.z.1.1 12.pw.z.1.1 12.q2.z.1.1 14.pw.z.1.1 15.py.z.2.1 15.q0.z.1.1 15.pv.z.1.1 15.q1.z.1.1 16.pz.z.1.1 1b.pz.z.1.1 1c.q0.z.1.1 1c.pv.z.1.1 1e.q0.z.1.1 1e.pv.z.1.1 1e.q1.z.1.1",
"1f.pz.z.1.1 1l.pv.z.1.1 1l.q1.z.1.1 1q.q0.z.1.1 1q.pv.z.1.1 1s.q0.z.1.1 1s.pv.z.1.1 1u.py.z.2.1 1u.pv.z.1.1 27.q0.z.1.1 2g.py.z.2.1 2g.q1.z.1.1 2u.q0.z.1.1 2w.py.z.2.1 2w.q1.z.1.1 2x.q1.z.1.1 2y.pv.z.1.1 2z.q0.z.1.1 31.py.z.1.1 31.q1.z.1.1 34.pv.z.1.1 34.q1.z.1.1 39.q0.z.1.1 3h.q1.z.1.1 fp.ne.10.15 fq.ne.10.3 fr.ne.10.14 fs.nl.10.8 ft.ne.10.g fu.ne.10.u fv.n9.10.8 fw.n9.10.2 fx.n8.10.1 fy.nd.10.1 fz.nc.10.4 g0.n9.10.1 g1.ne.10.a g2.ne.10.2 g3.ne.10.1 g4.nl.10.2 g5.n9.10.2 g6.nl.10.1 g7.n9.10.2 g8.ne.10.4 g9.ne.10.1 ga.n9.10.2 gb.n8.10.2 gc.ne.10.8 gd.ne.10.7 ge.nc.10.2 gh.nk.10.3 gi.nm.10.1 gj.ne.10.5 gk.n9.10.1 gl.n9.10.2 gm.ne.10.2 gn.nc.10.3 go.n9.10.5 gq.nc.10.2 gr.n9.10.1 gt.nm.10.1 gu.nc.10.6 gw.n9.10.5 gy.n9.10.3 h0.ne.10.6 h1.ne.10.s h3.ne.10.j h4.ne.10.b h5.n9.10.c h7.nl.10.1 h9.n9.10.1 ha.ne.10.8 hb.ne.10.i hc.n9.10.1 hd.n9.10.2 he.ne.10.3 hf.ne.10.5 hg.n9.10.2 hj.nl.10.7 hk.ne.10.e",
"hl.nc.10.a hm.ne.10.f hn.nh.10.2 hp.n9.10.2 hr.nl.10.3 ht.n9.10.2 hv.nk.10.5 hw.n9.10.1 hx.n9.10.3 hy.nl.10.e i0.nl.10.4 i1.nc.10.3 i2.nf.10.3 i3.ne.10.9 i4.n9.10.2 i5.ne.10.3 i6.ne.10.6 i7.nb.10.1 8p.ne.11.2 8p.nb.11.1 8u.n9.11.1.2 8w.nf.11.1 90.n9.11.3 9e.n9.11.1 9r.n9.11.2.2 ab.ne.11.1 ah.nm.11.1.2 aj.n9.11.2 ap.n9.11.1.2 aw.n9.11.2 b3.n9.11.1 b8.nl.11.1 bf.n9.11.1.2 bo.ne.11.1.2 br.n9.11.1 bt.n9.11.1.2 bt.nl.11.1 c7.ne.11.3 c7.nc.11.3 c7.ng.11.1 c7.nd.11.1 dp.nl.11.1 e7.ne.11.2 ei.n9.11.1.2 ey.nc.11.2 ff.nm.11.1 fj.nn.11.1.2 8k.n8.12.2.2 8t.n8.12.4.2 8w.n8.12.3.2 90.n8.12.4.2 95.n8.12.1.2 9c.n8.12.4.2 9d.n8.12.1.2 9l.n8.12.1.2 9s.n8.12.2.2 9u.n8.12.3.2 a5.n8.12.6.2 ae.n8.12.9.2 af.n8.12.2.2 ag.n8.12.1.2 ak.n8.12.1.2 ar.n8.12.1.2 at.n8.12.1.2 ax.n8.12.3.2 az.n8.12.1.2 b1.n8.12.1.2 b3.n8.12.1.2 b6.n8.12.1.2 b7.n8.12.1.2 b8.n8.12.1.2 be.n8.12.2.2 bk.n8.12.3.2 bs.n8.12.1.2 bv.n8.12.3.2 bz.n8.12.1.2 c6.n8.12.3.2 ck.n8.12.1.2 cl.n8.12.1.2 cs.n8.12.2.2",
"cz.n8.12.1.2 d1.n8.12.1.2 d3.n8.12.1.2 db.n8.12.1.2 dc.n8.12.7.2 ds.n8.12.5.2 e4.n8.12.8.2 e7.n8.12.2.2 e8.n8.12.1.2 eb.n8.12.1.2 ed.n8.12.2.2 ef.n8.12.3.2 ek.n8.12.1.2 ey.n8.12.b.2 fb.n8.12.2.2 fc.n8.12.2.2 fd.n8.12.1.2 fp.nb.13.1 fr.nb.13.1 fs.n9.13.1 fu.nb.13.1 fv.n9.13.9 g0.n9.13.5 g2.n9.13.2 g4.n9.13.2 g6.n9.13.1 g7.n9.13.5 gi.n9.13.1 gl.n9.13.5 gm.nb.13.2 go.n9.13.c gp.nb.13.1 gq.nc.13.1 gr.n9.13.3 gt.n9.13.1 gu.nc.13.1 gw.n9.13.6 gy.n9.13.2 h4.n9.13.2 h5.n9.13.d h7.nc.13.1 ha.nb.13.1 hc.n9.13.4 hg.n9.13.1 hl.nc.13.2 hm.nb.13.1 hp.n9.13.1 hr.n9.13.1 hs.n9.13.6 hu.nb.13.1 hx.n9.13.7 i2.nc.13.1 i3.nc.13.2 i4.n9.13.4 i7.n9.13.1 1.gj.14.2 1.hh.14.1 3.fy.14.3 3.hz.14.3 7.fy.14.2 7.g6.14.1 e.fy.14.4 e.h8.14.3 f.fy.14.m f.gf.14.4 s.gs.14.p s.fv.14.9 1j.fy.14.2 1j.gf.14.2 1o.fy.14.a 1o.gf.14.8 1r.fy.14.3 1r.hu.14.3 1s.fy.14.34 1s.h8.14.k 1v.gn.14.1 1y.gj.14.1 1y.hh.14.1 20.fy.14.3 20.hh.14.2"
].join(" ");
const EB4 = [
"21.gf.14.5 21.hh.14.3 23.fv.14.1 2d.gf.14.1 2j.fv.14.b 2p.gn.14.2 2u.gn.14.1 2v.hh.14.2 2w.gs.14.2 2w.gf.14.2 30.g7.14.2 30.hh.14.2 32.gj.14.1 3f.gn.14.3 3f.gf.14.3 3h.hu.14.2 3h.ft.14.1 3i.h8.14.7 3i.gf.14.7 3y.hx.14.4 3y.i4.14.3 3z.hh.14.2 41.gs.14.2 41.gf.14.2 42.h2.14.f 48.h8.14.2 48.hh.14.2 4d.i1.14.1 4g.fy.14.4 4q.i5.14.2 4q.hs.14.2 5f.gn.14.1 5g.gw.14.2 5g.g6.14.2 5h.hh.14.1 5h.gf.14.1 5q.gf.14.1 5t.ft.14.2 5u.fy.14.2 5u.h8.14.2 5w.gf.14.3 5z.fy.14.2 5z.gf.14.2 64.gs.14.1 6c.ft.14.7 6c.gj.14.4 6d.fv.14.4 6d.hx.14.3 6g.gj.14.f 6g.fy.14.e 72.fy.14.6 72.hh.14.2 75.gs.14.3 75.hh.14.2 7v.hh.14.1 7w.hn.14.1 7y.gs.14.f 7y.fv.14.f 82.gf.14.1 8e.hh.14.e 8e.gs.14.b 8h.h8.14.a 8h.gs.14.6 8i.fy.14.2 8i.gf.14.1 8j.gf.14.5 1.gj.15.37qo 5.g7.15.n5c 7.g6.15.12kw 9.gd.15.3uw m.gn.15.7i28 s.hk.15.255s t.hu.15.1e5k 1e.hu.15.12kw 1s.gs.15.33vs 1v.gn.15.37qo 20.hh.15.n5c 21.hh.15.1aao 2a.hu.15.n5c 2g.hu.15.yq0",
"2j.hv.15.4abk 2n.hh.15.1jk 2o.hh.15.bko 2p.h8.15.1e5k 2t.hz.15.0 2u.h8.15.n5c 2v.gd.15.n5c 2w.gs.15.bko 30.fv.15.12kw 3b.hu.15.bq8 3e.hz.15.1e5k 3f.hu.15.12kw 3i.gs.15.bko 3q.hh.15.n5c 3v.hz.15.0 3w.gn.15.255s 46.hu.15.n5c 48.h8.15.0 4f.hh.15.26pc 4h.fy.15.25xk 4t.hu.15.4380 4y.h2.15.1jk 50.hu.15.255s 55.hz.15.0 56.g0.15.bko 5a.hv.15.n5c 5f.gn.15.12kw 5g.hx.15.n5c 5h.gs.15.255s 5i.hz.15.0 5m.h2.15.n5c 5q.g7.15.255s 5t.fv.15.0 5w.gf.15.bko 5x.fy.15.36yw 64.gs.15.12kw 6c.fy.15.591k 6d.gs.15.4abk 6h.hu.15.n5c 6t.hu.15.1e5k 6w.hu.15.n5c 70.hu.15.2gw0 71.hh.15.1pq8 72.fy.15.2hns 75.hh.15.yq0 7c.hu.15.37qo 7e.gf.15.n5c 7f.h2.15.255s 7s.hu.15.n5c 7t.fy.15.n5c 7w.hh.15.2sb4 7y.gs.15.0 7z.gj.15.n5c 82.gf.15.n5c 84.gf.15.255s 85.h2.15.bko 87.hz.15.n5c 89.gf.15.25bc 8e.hh.15.255s 8h.hx.15.12kw 8j.gf.15.12kw fy.75.16.3 fy.3i.16.2 fy.2n.16.2 fy.3u.16.1 fy.1l.16.1 gb.12.16.1 go.7p.16.2 go.t.16.1 go.1u.16.1 go.3k.16.1 go.2a.16.1 i7.61.16.k i7.1q.16.9 i7.68.16.9 i7.4p.16.7 i7.12.16.7 lj.1f.16.2k lj.u.16.2i lj.16.16.1k",
"lj.3i.16.q lj.3s.16.p lk.2n.16.d lk.o.16.c lk.76.16.9 lk.1.16.9 lk.1r.16.8 ll.61.16.f ll.4r.16.b ll.87.16.8 ll.6q.16.4 ll.1r.16.4 lm.3t.16.8 lm.16.16.7 lm.7r.16.6 lm.1f.16.5 lm.64.16.5 ln.75.16.d ln.2g.16.8 ln.4h.16.6 ln.1f.16.5 ln.2y.16.5 lo.12.16.6 lo.27.16.4 lo.6m.16.4 lo.3i.16.3 lo.51.16.3 lp.2y.16.6 lp.3h.16.4 lp.4g.16.3 lp.5u.16.3 lp.73.16.3 lq.14.16.8 lq.v.16.6 lq.7j.16.5 lq.6z.16.5 lq.28.16.4 lr.7t.16.5 lr.1e.16.4 lr.6v.16.4 lr.1m.16.3 lr.4i.16.3 6.13.17.d 6.1v.17.b 9.2r.17.c 9.1v.17.b 9.13.17.b 9.6l.17.7 v.65.17.8 12.2i.17.b 1e.41.17.8 1e.l.17.7 1v.13.17.f 21.6c.17.8 21.1e.17.8 21.41.17.8 2n.7i.17.8 2n.21.17.8 2n.6c.17.8 2n.1e.17.8 2n.41.17.8 30.l.17.9 3k.2i.17.7 3u.65.17.b 4a.13.17.7 4e.5f.17.7 4z.5t.17.c 4z.7y.17.b 4z.40.17.a 4z.5s.17.8 4z.1g.17.7 50.2s.17.9 50.l.17.8 5t.2i.17.e 5t.12.17.b 5t.5s.17.9 5t.66.17.9 5t.65.17.8 5t.8.17.6 66.2i.17.8",
"6c.1e.17.8 6c.41.17.8 7f.5t.17.c 7f.2i.17.b 7f.66.17.9 7f.12.17.8 7i.21.17.8 7i.6c.17.8 7i.1e.17.8 7i.41.17.8 7v.9.17.h 7v.6l.17.8 8k.7n.18.4 ba.35.18.4 ba.16.18.4 ba.52.18.4 ci.85.18.4 cr.5b.18.c ct.7s.18.c cu.5b.18.6 cx.8f.18.c cy.2q.18.c d0.61.18.2 d0.87.18.2 d0.6q.18.4 d2.2x.18.c d3.8g.18.4 d4.m.18.4 d8.89.18.a d8.83.18.6 d9.7z.18.4 da.6v.18.4 da.8i.18.c dc.5x.18.o dd.3s.18.1 de.5x.18.8 df.g.18.4 dg.4a.18.c dh.2q.18.c dj.47.18.8 dk.80.18.8 dl.4a.18.c dm.86.18.o dn.5x.18.c do.j.18.g do.0.18.4 do.2h.18.c do.7x.18.1 dp.34.18.4 dq.7v.18.4 dr.82.18.c ds.3w.18.c dt.53.18.6 dv.1p.18.4 dx.1j.18.2 dy.7y.18.c dz.1i.18.c e0.8i.18.6 e1.4k.18.4 e2.8.18.c e3.86.18.c e4.4a.18.c e5.5x.18.c e6.7w.18.2 e7.8e.18.c e8.4a.18.o e9.8j.18.c ea.2q.18.c eb.52.18.4 ec.62.18.4 ec.4v.18.4 ed.5x.18.4 ee.3q.18.4 ee.6a.18.4 ef.8b.18.2 eg.4a.18.c eh.4a.18.c ei.v.18.c ej.5n.18.8 ej.24.18.g",
"ej.8h.18.c ej.81.18.4 ek.3m.18.c el.5b.18.c em.28.18.8 en.5x.18.o eo.1m.18.c ep.8g.18.c eq.4a.18.o er.7t.18.4 es.7h.18.c et.4f.18.c eu.5.18.4 ev.8d.18.c ew.2j.18.c ex.33.18.c ey.3q.18.c ez.2l.18.4 ez.2t.18.4 f0.4y.18.4 f1.5n.18.4 f2.8.18.o f3.8c.18.2 f3.4y.18.2 f4.8a.18.c f5.4a.18.c f6.4f.18.o f7.g.18.4 f8.4a.18.c f9.84.18.c fa.0.18.4 fb.34.18.c fc.4a.18.c fd.3q.18.4 fd.6x.18.4 fe.4f.18.c ff.4a.18.c fg.y.18.c fh.43.18.4 fi.5x.18.c fj.86.18.c fk.88.18.o fl.7u.18.e fm.28.18.c fn.1b.18.c fo.a.18.c 8n.1n.19.1 8n.i.19.1 8n.w.19.1 8n.35.19.1 8n.f.19.1 8n.4x.19.1 8n.61.19.1 8n.16.19.1 8n.3i.19.1 8n.4i.19.1 8n.1r.19.1 8n.7v.19.1"
].join(" ");
const ESA = [EA0, EA1, EA2, EA3, EA4].join(" ");
const ESB = [EB0, EB1, EB2, EB3, EB4].join(" ");
const LAY = "15z.gv.2iyq.r2s 18d.gz.149f.r2s 15n.hu.2qkn.r2s 179.m7.b0kv.r2s 1a2.ik.9j97.r2s 13w.id.5fif.r2s 18f.i1.2by7.r2s 16d.o9.2ug1.r2s 17v.rc.2k5w.r2s 17i.k4.gnt.r2s du.lp.7xpx.d0 19y.mj.ckz.r2s 94.nv.7pxe.d0 1ek.gc.1zd1.r2s 18z.j5.pem.r2s 13u.u8.9yd.r2s 10w.cr.lo9.r2s 1e1.dt.clj.r2s 16v.hi.i7n.r2s 10z.qc.9r0.r2s 142.jg.12oh.r2s 15a.j6.i6m.r2s 12v.ff.589.r2s b9.jk.g52.d0 17t.sr.5e1g.r2s 7b.dq.8ld.d0 1bo.sk.avif.r2s fn.jw.9xgx.d0 18e.jv.qs6.r2s 16s.9d.7l2.r2s 150.kk.fuy.r2s 17d.f3.43tq.r2s 12o.95.9lb.r2s ep.k5.uab.d0 10k.e3.3dj5.r2s 11z.kp.a4q.r2s a9.he.buu.d0 ao.kf.d4z.d0 16a.if.fqs.r2s 12p.ib.5u5.r2s 11y.93.32ry.r2s 8v.ew.14vt.d0 176.im.f59.r2s 1dq.nr.9dh.r2s 189.uc.5nj.r2s 11w.qx.2ghv.r2s 1bn.me.k79l.r2s yv.mb.4zi8.r2s ik.f0.7n0p.d0 1d0.i2.2muj.r2s ak.pe.958.d0 16r.kf.m3h.r2s 18v.pf.68t.r2s 10a.87.ixa.r2s 14f.tb.472.r2s y0.jh.3kv.r2s 7d.ht.a318.d0 ec.ik.bcc.d0 11o.cq.5mb.r2s 15a.mp.amk.r2s xs.n4.42b.r2s 18k.rx.ilv.r2s iv.gs.9ht.d0 1bi.ox.bj8.r2s aj.qn.88n.d0 17a.a8.3up.r2s lb.o1.4qe.d0 119.sk.494.r2s ej.dh.52az.d0 1ap.w1.8nf.r2s 9s.7c.3o0.d0 15w.6z.3e9.r2s 137.v0.8w0.r2s 13t.ns.3b0a.r2s gn.i0.a33.d0 19j.b4.5jvb.r2s 60.ow.1lz0.d0 ev.hc.9o9.d0 7h.kq.4de.d0 6i.e2.lrh.d0 117.f6.27lp.r2s yg.oi.2k6p.r2s 17o.hg.8k3.r2s 16c.sp.5wc.r2s 1g1.h9.1lw5.r2s di.a2.3wa.d0 k0.iv.64x.d0 19x.ra.3so.r2s cp.hr.gtw.d0 11z.op.2w7.r2s 1bi.re.1gcg.r2s 1ds.m7.18lb.r2s 1ap.rf.687.r2s 15p.nk.5o2.r2s 10t.mf.hocd.r2s 16q.ei.7cu.r2s 1ed.lg.26y.r2s 17d.xk.59x.r2s zp.t7.43b.r2s 1cb.dw.48c.r2s x9.fc.c7w.r2s 1c5.ez.3n9.r2s 7o.cc.2tm8.d0 1cv.k4.4mn.r2s 8k.ih.y8u.d0 9q.rq.327i.d0 6u.py.2s6.d0 hr.qk.307.d0 1f1.hw.3or.r2s e1.he.8ev.d0 dv.g5.8vo.d0 1ga.p1.3ur.r2s ec.sn.as3.d0 12s.jw.v1oz.r2s 1e9.hf.4cy.r2s 15j.uy.32g.r2s 5n.bu.2nc.d0 4z.l2.keb.d0 1cd.cs.1esb.r2s fl.v5.3od.d0 z2.ht.5qe.r2s 1d4.bg.2qq.r2s jb.fs.lm6.d0 1dp.a7.kt2.r2s ck.7b.36h.d0 93.je.452.d0 zq.h6.3qk.r2s 7u.ry.3ta5.d0 i9.o0.5m6.d0 jd.jh.2ww.d0 1ge.j4.3jq.r2s 18s.eh.9m6.r2s 16r.pk.961.r2s 1ed.n2.311a.r2s 1ca.bn.35u.r2s h1.cy.475.d0 1a3.tr.206.r2s be.lc.cfn.d0 dr.rs.3f8.d0 js.b5.2ik.d0 17s.wl.5eg.r2s ym.nd.74z.r2s 87.jz.2lo.d0 19y.9c.64a.r2s 15i.81.45g.r2s 1bw.jm.34h.r2s 13d.hm.25x.r2s 184.vk.3wb.r2s il.qm.5rr.d0 kj.hz.7kp.d0 i2.83.36n.d0 cx.98.646.d0 103.cz.1q8r.r2s 1cm.uk.2sb.r2s 85.dl.6mq.d0 d3.gq.1x6.d0 zh.nh.2pn.r2s 1ao.8r.3z5.r2s dr.va.gft.d0 1ep.bh.2h5.r2s 5g.k1.48w.d0 cw.k1.e9l.d0 1c7.80.69g.r2s bt.i7.8ly.d0 17m.u0.2hph.r2s jl.9y.bvc.d0 173.6o.30am.r2s 1el.pq.7ke.r2s 6n.ie.22x.d0 59.nm.4c9.d0 zp.kf.854.r2s xm.pj.1y1.r2s 1c4.ai.zwb.r2s gk.9i.srv.d0 15j.ex.16i40.r2s 18y.vv.1029.r2s 1fl.ea.7r3.r2s 1ez.m8.2a9.r2s 90.b1.3g5.d0 18d.88.22k.r2s 1fi.n4.24u.r2s 1dx.be.2pf.r2s cx.pg.1fh.d0 d0.l6.26i6.d0 e3.u1.3yi5.d0 z9.pp.242.r2s 86.az.2zg.d0 8u.9q.1w36.d0 hd.nw.350.d0 zb.j6.24lm.r2s 125.e0.367.r2s 18z.7g.25i.r2s km.rb.c2g.d0 14g.wo.2bj.r2s ek.mg.1az.d0 x7.cj.1rf.r2s km.lk.360.d0 116.80.2a9.r2s ch.tq.3o7.d0 78.tj.2k1.d0 4e.nc.37b.d0 4e.hs.203u.d0 fh.9g.2mr.d0 jf.qh.4n9.d0 1a8.7r.18cz.r2s 10h.sy.3iq.r2s gl.sv.1m2.d0 c9.lm.1mn.d0 ib.ug.5wv.d0 131.nu.2e6.r2s i9.t7.888.d0 1b3.5v.385.r2s 1g2.m4.ck2.r2s 141.sd.1sr.r2s 1ca.r7.3nq.r2s r8.dt.1z0.x1e 1av.uy.cok.r2s 16m.ra.500.r2s 56.oy.zqu.d0 ab.tx.178.d0 fp.qv.p70.d0 1dx.ez.1es.r2s km.el.1ci.d0 c8.8j.5yn.d0 1ci.sb.35q.r2s 1ea.si.1du.r2s xi.dk.1kc.r2s 156.xd.kir.r2s dq.6v.3fxn.d0 149.65.17l.r2s gj.fg.1w1.d0 13t.xd.2gq.r2s 154.4a.2g1.r2s 1e6.8y.1gb.r2s 19j.x2.1so.r2s ix.cp.4ny.d0 6u.r5.8j8.d0 16c.66.306.r2s 11a.6w.2ee.r2s k4.8h.2j8.d0 150.vv.2jr.r2s cl.en.1fh.d0 xb.iu.30k.r2s vn.lo.eeu.r2s ew.la.j5.d0 l9.kt.2x3.d0 12w.81.6hl.r2s yw.tb.3hv.r2s 4k.bb.1a4.d0 lt.jx.a35.d0 7y.7a.4gz.d0 ww.jw.ob8.r2s 1bf.8b.6sy.r2s 1eu.dz.9yi.r2s xw.ej.y8.r2s xr.aq.5m7d.r2s vo.gf.4ac.r2s yf.po.28y.r2s ef.7m.8j7.d0 ez.xf.l0c.d0 kz.jb.2gbk.d0 g5.8h.1c71.d0 1de.8z.15o.r2s 190.5y.b9s.r2s 15j.5k.175s.r2s 1fj.lb.gnp.r2s 19c.9z.1ls.r2s lv.hb.39y.d0 5n.g6.1lz.d0 197.y2.37o.r2s 116.aa.302.r2s 114.94.2f6.r2s j4.t4.37fr.d0 1fx.o1.27q.r2s js.ro.30i.d0 6y.os.2vr.d0 kq.df.55m.d0 135.xy.41z.r2s 1ck.vo.61k.r2s hf.t4.1vu.d0 me.ex.sy.d0 5a.sn.1sh.d0 f0.8i.1xc.d0 ye.fh.1tb.r2s 3t.lp.nz.d0 zf.s1.3m6l.r2s l2.po.e5.d0 19n.6t.1qx.r2s x7.h4.2ur1.r2s ld.me.1mid.d0 1er.f7.r2.r2s 1e4.rf.ui.r2s kn.ay.1ox.d0 m0.na.1a0x.d0 12i.vm.9au.r2s 120.un.30.r2s 92.62.1j5.d0 w9.j7.kyv.r2s w8.fc.ig.r2s e4.wy.mj.d0 9l.uq.m6.d0 16v.58.3gy.r2s wk.l1.sf.r2s 119.v4.19a.r2s mj.o9.a2.d0 ao.7l.jr.d0 1fm.py.1m.r2s 3d.pm.3w.d0 hc.fm.xa1.d0 fu.gs.1jdv.d0 95.h8.2cye.d0 15x.l2.aod1.r2s hj.h3.1rpd.d0 13q.ew.1bfy.r2s c8.q4.vy5.d0 gh.kn.119q.d0 1a0.nn.ydt.r2s i8.ms.1edq.d0 8i.cb.1gip.d0 9s.f6.15b2.d0 ax.id.1o31.d0 176.s3.xwv.r2s cj.r3.xkk.d0 14w.bx.lpo.r2s hq.ek.xsc.d0 fq.l8.nwq.d0 dg.ta.1od7.d0 i5.g3.1jez.d0 f3.rt.192m.d0 qn.gi.15wj.x1e 9c.cg.thh.d0 18x.fj.1o1w.r2s gq.gr.1au6.d0 iv.ik.137v.d0 15k.b5.1vdi.r2s ay.dg.vi0.d0 9l.i8.1bix.d0 a9.j2.1k0b.d0 195.n9.1wco.r2s 9w.gb.wuy.d0 qc.ez.jbq.x1e 10f.fe.hz5.r2s h9.rr.qxk.d0 17s.po.1flq.r2s i1.lm.v4m.d0 j4.nw.g4v.d0 1ap.oy.1uag.r2s 120.f6.298k.r2s ha.mq.1bwd.d0 gf.nh.ln4.d0 7t.pm.11t2.d0 zo.fs.yrc.r2s 11h.n4.xxc.r2s ar.fs.1up6.d0 17c.du.14xj.r2s hy.da.ykt.d0 12y.eb.vqr.r2s dm.cs.10rc.d0 116.o6.1cro.r2s c4.oo.1aja.d0 9o.pc.12f7.d0 1c0.hu.1x78.r2s 1a6.h8.ojc.r2s 1bn.nn.11ec.r2s 1aa.q6.tvx.r2s ed.oz.1133.d0 1bu.g0.16ln.r2s 179.qk.2j6g.r2s 1ck.gw.gh0.r2s fi.nv.1hqe.d0 184.op.111t.r2s bm.fn.18sy.d0 cg.fy.p63.d0 1au.ht.13nh.r2s jw.nk.ho2.d0 ap.ru.lfy.d0 em.nt.vb8.d0 yd.ky.wco.r2s 8w.g4.orn.d0 15u.p4.1k2s.r2s 124.jb.1qzb.r2s 11e.jy.x1v.r2s 15x.dy.312e.r2s 19k.eh.wfc.r2s b8.ar.jc3.d0 12b.t2.10gp.r2s aw.sy.m23.d0 125.bj.16az.r2s 12p.mi.15he.r2s dh.ok.22cp.d0 131.sb.xlb.r2s 112.rg.1mer.r2s 1c7.kr.1eoy.r2s 1df.jc.ktv.r2s ae.lk.w5q.d0 166.8n.1jrp.r2s 109.jn.1t32.r2s fo.hy.1bcv.d0 16e.am.vvc.r2s 6z.jn.11mj.d0 jq.kv.sn0.d0 19q.jp.13ed.r2s cc.mu.zr2.d0 8t.mb.ue0.d0 cx.nx.1ea6.d0 19w.os.1n6u.r2s 196.qy.18gr.r2s 9y.o3.12d1.d0 1ci.iw.x5j.r2s 16m.ul.uxf.r2s as.o1.sig.d0 189.a1.10n4.r2s 19a.sb.108s.r2s 138.d7.14a9.r2s 104.li.z03.r2s d7.bm.zyq.d0 ei.f2.w4c.d0 17s.ca.wya.r2s kz.gy.lir.d0 jh.hq.15my.d0 eg.9n.rpj.d0 17l.nj.2b01.r2s 129.nl.d0z.r2s z8.lb.uuk.r2s dv.e7.1jo8.d0 i2.j8.14si.d0 14d.ou.mr9.r2s 12q.q5.1x3m.r2s i3.rw.1cpa.d0 ix.lb.rsw.d0 76.gi.o8x.d0 8t.ks.1a9u.d0 a5.ct.v6a.d0 h0.lm.168c.d0 12w.br.nhg.r2s 1ca.op.vow.r2s 1cq.pr.z8e.r2s 84.ln.1dj9.d0 sf.pt.236i.x1e 13j.q9.tlz.r2s yi.il.1fgr.r2s 10f.gp.17w2.r2s cz.sf.vbq.d0 10k.bl.tlk.r2s 165.qb.w7r.r2s 9m.qk.14hh.d0 15u.ru.1mgy.r2s 18g.qf.vu7.r2s 1bd.e7.q7g.r2s 9k.lc.13l9.d0 rt.r6.shb.x1e 19p.c7.y20.r2s bc.ce.1go8.d0 jt.dj.176v.d0 120.aa.198g.r2s z3.ev.11w0.r2s f3.bp.qsc.d0 fr.tu.s1d.d0 11c.dy.x98.r2s 12a.hd.qci.r2s fe.mm.1ow1.d0 qo.dm.8hy.x1e 167.vm.wb4.r2s 11z.m5.1obs.r2s 13w.g5.1p3f.r2s 113.gd.uzi.r2s 15f.t4.1dxs.r2s a8.n2.1knm.d0 14z.ag.es8.r2s 1aa.ki.19di.r2s sz.dl.870.x1e gg.rf.oj7.d0 1ad.er.19yh.r2s 1d2.lf.14s4.r2s i3.pa.12hi.d0 1b8.q7.2948.r2s 1an.lh.2m6c.r2s yh.qw.g0b.r2s za.qv.fzk.r2s 17o.b6.1al3.r2s yd.h2.gpo.r2s 14r.7j.1k4n.r2s 12g.cv.1fqy.r2s 1d7.ds.fvc.r2s 16y.tf.mwm.r2s 18d.6m.cxm.r2s t0.pa.11i8.x1e gv.am.eea.d0 1aw.tt.dmr.r2s 1ce.m0.lmh.r2s 10a.9b.ixt.r2s 1ey.kl.nio.r2s 15u.9t.2bc4.r2s 7b.b4.a8n.d0 q4.nj.q45.x1e 10t.u2.sq3.r2s pn.iq.hxv.x jm.ep.nmi.d0 1d3.qu.1jqr.r2s 153.6i.qz6.r2s 1dw.if.1mij.r2s xr.g8.dc0.r2s sf.as.5uk.x1e 1al.cj.72t.r2s ng.ie.ipp.d0 176.cl.7zc.r2s 4c.g1.56r.d0 17s.7e.dyi.r2s bx.bg.6ad.d0 qm.of.6tc.x1e a4.vq.4oc.d0 br.6s.i0m.d0 qp.ui.nwf.x p3.kx.pqe.x rm.se.7gj.x1e 8w.sj.ege.d0 sy.hb.4gw.x1e x1.mr.794.r2s 15q.wj.jz6.r2s cj.ce.6br.d0 tm.qn.ji8.x pu.cm.nwj.x sg.vw.o1a.x 8q.rd.6md.d0 u9.gx.9ut.x zc.dc.50n.r2s 1e7.op.6ce.r2s pz.8r.d5m.x s8.4v.7cq.x u2.s4.1040.x tm.8q.lr2.x 18i.t8.kn.r2s t9.w0.5jg.x uh.kh.af5.x t8.om.2r8.x1e yz.ca.3uw.r2s po.sm.9q0.x ru.y2.e4c.x qk.9m.1e0.x yq.b7.4s8.r2s 5z.rb.6j0.d0 rg.v5.1ig.x t8.9x.2h9.x lj.ep.yn.d0 u8.cc.3rk.x qc.tz.6qi.x p5.fu.44c.x rl.6b.4cy.x ud.pd.2bc.x qp.5q.2eo.x sf.y4.v4.x pd.jq.1rw.x tf.s5.33e.x q9.g0.1wy.x1e tk.ab.1o0.x q9.93.2.x oz.oc.23u.x qs.xo.2fi.x t8.6d.11u.x rn.wp.3m.x q0.v6.2s.x pe.b3.dw.x rm.49.u.x uk.ha.32.x ua.li.0.x 182.l2.9ruo.r2c 11y.gj.1os1g.r1y s1.h1.fxuc.x1n 7z.ml.2s5u.db 10x.li.ayy2.r2g t6.fe.92i6.x1r 13y.h8.8z3e.r1z hz.c4.1vbm.d0 t2.j1.50sm.x1g ro.jy.a172.x1m sd.g8.2rkq.x18 rb.mw.a42y.x1a c2.h0.fhee.d4 10d.ag.vjk.r2s rx.nn.g9vo.x15 6e.kh.23d2.d0 5q.hp.19ka.d0 sf.mv.74ky.x1l aq.mf.brj8.dq 1e0.cm.2qrk.r2s fd.p0.4092.d0 sb.ly.i63s.x1q zb.ok.18is.r2s 11l.tm.1q8a.r2s 134.gy.7hd8.r2a fm.c9.5el0.dv ss.l5.lzmw.x1p g4.ps.5bcc.d0 14b.9w.x0m.r2s ix.p9.2mmy.d0 rc.hl.4zqu.x1m 183.df.1hn4.r2s qg.mo.7ku8.x1b py.hn.3f84.x12 ri.j2.bj1o.x1g qe.kz.37hs.x18 qq.jl.r1e8.x1a qr.ec.63em.xz t2.jw.4v2s.x1f rp.ku.3fzw.x1r 13i.mm.s1g.r2s 131.kq.1aao.r27 14m.pq.61vm.r2e qw.fq.7y9k.x1f sr.o2.bgvm.x1o 6q.mn.fz0.d6 18q.uv.25bc.r2f 12s.p0.1z7w.r2s 13r.vw.2lb6.r2s bm.mi.3wvy.d5 147.lp.9c2w.r25 t8.bo.7gj8.x tp.lg.kz64.x1o jz.gs.3nao.d0 ts.kk.17iy.x se.kd.3ya8.x1f 10y.ij.fk5a.r28 18w.ah.37yq.r1v 1d6.cm.3q2e.r2s q6.q0.10fe.x st.cv.47ek.x1p 13x.v3.3lew.r2g 19j.8d.2g70.r2s r3.m2.4o7k.x1g 14s.jt.bcno.r1z ce.rv.6pok.dm ft.sg.7mb0.d0 1d0.ob.5b4k.r2s 13z.dt.54aq.r2s t8.q1.2mr4.x 177.fy.bckm.r20 g3.ai.7qe8.d6 ro.po.1270.x1i tw.fr.vli.x 1bf.im.217a.r2s 12n.lm.9h0o.r27 qz.kg.2fje.x1q ru.i9.2rkq.x16 13b.9j.6e0k.r2j rx.qe.45ro.x12 gb.iq.c62k.du sz.9b.29po.x tm.hi.2m3s.x1u qt.nr.2wt2.x16 rr.fo.6kdq.x1p 8d.qs.1y9g.dg 1bh.d3.1ls0.r2s rh.of.9hcc.x1d 19o.fv.63wo.r2b pr.gd.mqm.x th.nl.3zm0.x1o 7l.up.1r020.d0 14d.cu.qjve.r2s 134.wj.ihwi.r2s 13n.c6.sl4m.r2s fo.fl.afwi.d0 9v.dz.12bmq.d0 j7.k8.p5w8.dh wk.hw.7jeu.r1w 1bp.6w.7bhu.r2s mb.iw.6w7u.d0 c5.5p.6v4o.d0 pw.op.p2ps.x14 1fa.oy.4jr0.r2s kv.sh.4c1i.d0 3f.jx.41ms.d0 9s.k2.e2dz.d0 6z.sc.3ooe.d0 kf.9p.3g4c.d0 ct.xd.3fzw.d0 70.8o.3ecq.d0 et.uo.6zha.d0 1di.u5.3dcw.r2s n7.lf.35ny.d0 js.p0.fa0f.d0 1br.tp.2wem.r2s 18i.c2.2r1a.r2g 53.rc.2mm4.d0 c0.9w.2y3q.d0 121.7y.2aoo.r2s dw.kh.4pz.d0 bx.ka.29bt0.d0 tq.cw.9h1s.x 6u.ck.6x8h.d0 hn.9t.98er.d0 lh.id.4ac4.d0 xy.bt.2oef.r2s 18n.ww.2sb4.r2s da.7z.31vj.d0 13a.j1.w08c.r2s 18y.m6.wzre.r2s rp.7s.14ic.x rp.8y.1px6.x 5r.ek.uv4.d0 46.kj.bxi.d0 bh.7z.l7w.d0 1cw.aa.k28.r2s pl.le.hqw.x iq.ad.k5i.d0 jw.m5.1nlso.d0 tz.dz.nkrk.x u3.q1.a46e.x qs.82.52eo.x ph.nx.2868.x sq.7h.1r2u.x r7.58.1czw.x 16k.jg.1nff.r2s de.ic.1ekb.d0 ca.j7.t5c.d0 14i.l0.gt8.r2s h1.br.b50.d0 17s.gg.9u6.r2s 19q.dc.81m.r2s 13d.5w.7n1.r2s 16x.nm.6i0.r1y 5z.j5.5rm.d0 cd.nk.42n.do iw.bj.3xe.d0 110.p9.3wf.r2s ev.g5.3vj.d0 rf.em.3nv.xy 61.cz.3mg.d0 12s.ag.3i1.r2s 1ao.j9.3hg.r2s 9u.ba.5w3fu.d0 sc.9y.2bc28.x sd.td.1vksa.x q0.ro.2ix5c.x t0.v8.1hwl4.x 77.nn.1jtbk.d0 g9.mb.1f6ee.d0 zj.ar.1brwo.r2s d8.mj.1aab8.d0 qq.sf.12ex0.x 1fd.jj.10dkg.r2s 1ew.cr.10cq6.r2s ba.9a.sk1q.d0 pf.f3.pxn4.x s0.6z.pfxc.x th.gl.23kv7.x r5.tt.k118.x sf.8a.jkym.x td.te.j2dg.x sj.uc.hmv0.x r0.vz.f2to.x tx.od.dwt6.x qu.8y.fce8.x qw.6j.bfko.x s5.cb.a5x2.x1t 5w.lf.9zk6.d0 pd.mq.9qg4.x tc.80.892g.x s5.x6.7ps0.x pt.ak.7bt8.x ub.ik.6v65.x pc.h1.bwpc.x px.td.5ov0.x rx.5j.54m4.x tg.ua.51bs.x p6.hx.4ymd.x tx.b4.4vxc.x ra.x7.44j8.x qg.7a.3l8s.x ub.nh.3i9n.x ph.po.3a7k.x so.61.3282.x su.wq.300w.x pc.d5.2zlm.x ui.fb.2x0m.x q6.vq.2wx8.x zt.ee.a.r2s 1c7.pb.a.r1v 11e.hj.0.r2s qa.c8.0.x14 bc.st.0.dx wq.m0.0.r1v ej.b1.0.de 121.s0.0.r2s tc.i1.0.x1e tw.u0.0.x oz.j0.0.x tx.9f.0.x rg.yp.0.x q3.6w.0.x uk.ml.0.x pq.qw.0.x pc.rd.0.x sl.4l.0.x t1.xg.0.x p5.do.0.x uk.dw.0.x tl.eh.0.x qh.xf.0.x r0.4d.0.x sb.6f.0.x u9.ro.0.x ry.vu.0.x ox.md.0.x ti.6t.0.x s2.z7.0.x pj.8x.0.x up.j9.0.x pn.uc.0.x s0.3j.0.x to.w1.0.x ot.gt.0.x u9.ao.0.x r2.z1.0.x qe.58.0.x ul.ot.0.x oz.pu.0.x t0.4o.0.x sp.yw.0.x p6.bg.0.x rr.ge.hw.x19 15s.d6.2n.r2a 147.md.hv.r2p sh.p8.2s.x1p 19r.9t.0.r1v rr.md.ml.x17 168.fh.z.r2s sq.ih.jy.x1l hr.e2.0.dm 18x.gw.8r.r2a 1c6.h6.a.r1y ry.ei.1fk.x19 18v.kl.4q.r2k 14r.od.65.r2j 13h.fq.b2.r23 ip.km.v.dt bw.el.3c.du ez.jg.0.dx so.jg.0.x1t q8.ay.0.x 19c.i4.0.r2s 16o.n5.0.r2s 12n.76.0.r1v rv.hq.0.x1e i8.qa.0.dx u2.jp.0.x tx.m8.0.x 6h.be.0.d0 uq.fs.0.x q3.eh.0.x d9.qq.0.d0 pv.pb.0.x 1du.qc.0.r2s q3.wy.0.x rd.38.0.x 147.ne.0.r2i 14f.i9.0.r2e 143.96.0.r1z 157.ma.0.r24 12f.ar.0.r1z 1aq.q0.0.r1v tu.ju.0.x1q 146.ep.0.r2e 19k.ge.0.r1y 14e.g5.0.r22 199.li.0.r2h y5.k0.0.r2b 17r.mi.0.r2f 13z.q2.0.r2g 18j.oc.0.r2e qu.pp.0.x18 t6.mo.0.x1e 1at.c0.0.r2b qt.qa.0.x1e te.fx.0.x1e 15w.bk.0.r23 194.pw.0.r2g y4.9n.0.r1v q2.lf.0.x1e r3.rw.0.x1e pt.k8.0.x so.bk.0.x1e ra.ad.0.x1e qb.m4.0.x1e sk.rq.0.x1e rt.sz.0.x1e 1eo.k7.0.r1v qf.d2.0.x1e tm.j5.0.x1e td.ky.0.x1e qi.qd.0.x1e sl.by.0.x1e s0.aq.0.x1o rv.9i.0.x1e 15b.tw.0.r2b sy.r7.0.x1e xc.s4.0.r1v 16d.5r.0.r1v 1af.ut.0.r1v py.i6.0.x1e td.ds.0.x1e re.t9.0.x1e 17c.v5.0.r2s 16q.gc.0.r2s 16p.ll.0.r2s x9.lk.0.r2s w6.nj.0.r2s 1cf.nb.0.r2s 17i.l8.0.r2s zr.bv.0.r2s 17x.ix.0.r2s 4u.cg.0.d0 1eo.ix.0.r2s 109.rt.0.r2s wo.g9.0.r2s n0.gl.0.d0 11d.bh.0.r2s 1bt.9e.0.r2s 1do.kq.0.r2s 10m.hw.0.r2s 104.pk.0.r2s gv.xx.0.d0 17s.95.0.r2s 1b5.f9.0.r2s 3r.c3.0.d0 zs.mg.0.r2s 1a2.sk.0.r2s z0.gd.0.r2s 1d2.ew.0.r2s 13e.tb.0.r2s 16l.7l.0.r2s 16y.w6.0.r2s dt.nd.0.d0 12n.l2.0.r2s 180.er.0.r2s cn.sr.0.dh 177.on.0.r2s b2.gz.0.d0 g8.jb.0.d0 13g.r7.0.r1y 76.f5.4l96.d0 f0.tb.btu.d0 j7.uc.hd.d0 8w.78.a5.d0 4u.oh.96.di 1d4.mu.3cx.r2s 4m.jh.30b.d0 lt.p1.3az.d0 ww.nz.41ax.r2s 19z.ux.11h.r2s dh.58.coj.d0 1db.ry.q08.r2s 1ay.79.3ljx.r2s 1ed.tl.20y.r2s 3v.it.1s2.d0 161.4p.4c2o.r2s 51.q2.16p.d0 lq.rx.2k8.d0 3t.f3.17vh.d0 db.wd.9oz.d0 5j.mh.qh.d0 7x.8h.19x.d0 wz.bh.36w.r2s 14n.56.1j5.r2s 127.6u.4pi6.r2s j7.vj.1n1.d0 cl.4p.151.d0 97.tn.ox6.d0 my.pa.1gx.d0 hf.uf.16y.d0 66.nq.z9f.d0 fw.xq.1ap.d0 fm.7j.17h.d0 1gp.hv.4tzi.r2s 70.7h.uw.d0 z9.ui.4heo.r2s kr.c7.1pjd.d0 82.vu.2s1.d0 82.t4.38a.d0 8p.q7.4lo.d0 12p.u2.y3.r2s h5.wt.37x.d0 51.f8.z6.d0 hc.vn.10a.d0 10i.vg.1la.r2s mp.hs.2n9.d0 vw.ke.1d5.r2s 1gw.gl.2te.r2s l0.tn.x9.d0 fc.wb.2nx.d0 19t.w1.1q7.r2s 1fi.fk.1c0.r2s hb.8p.43n.d0 zq.vo.2r7.r2s xo.qs.cek.r2s 90.do.36q.d0 k9.q5.kzk.d0 1fr.ig.46b.r2s 16v.yf.8e0.r2s 1ad.6a.1vy.r2s 47.pw.3sn.d0 9e.we.174v.d0 kk.ol.r2.d0 ju.cd.286z.d0 mh.dn.17v5.d0 i3.wu.rl.d0 8e.u9.ijh.d0 d2.uk.3ke.d0 wp.i4.2sr.r2s np.kb.24k.d0 m8.q4.yia.d0 k4.u2.aro.d0 g9.6p.10d.d0 wu.ee.85v.r2s 1gj.n1.15lh.r2s 189.xv.6mfz.r2s 7z.9q.1jo.d0 tk.mo.194f.x1e y4.tb.6g6.r2s 1h1.lw.t9.r2s yl.a4.494.r2s fm.5t.1m8k.d0 1fb.gr.ujg.r2s 1bf.x0.gc.r2s 1gz.jv.6r0.r2s 1gk.l1.un.r2s 55.ij.2ixq.d0 ja.8s.mt.d0 3f.o9.1gf.d0 1gc.dd.eb.r2s 9o.8k.4yd.d0 11t.w4.7o7.r2s 15f.yq.1b0.r2s ww.qk.10p2.r2s dx.8r.1gk4.d0 kd.fq.69.d0 10d.73.1czy.r2s c1.wn.1ha.d0 37.i1.al5.d0 re.oh.d.x1e g8.wn.8m.d0 m0.lk.1ih.d0 ko.n2.zdo.d0 ax.6e.rr.d0 i9.vo.1g9u.d0 1g8.g0.1mf.r2s vp.ig.33ot.r2s ic.6i.1d4.d0 1ei.a8.30e1.r2s by.uv.1wjb.d0 1cz.7t.abp.r2s mj.r7.mm.d0 13p.8a.sr.r2s a1.xc.1ke.d0 w5.hb.2rj.r2s x2.rv.mz.r2s ei.vv.b4.d0 o4.j3.in.d0 dn.xy.2bt.d0 1ev.nz.1mn7.r2s 13q.4x.fko.r2s 5x.q3.18x.d0 133.6y.972.r2s ev.51.1qb.d0 74.9w.9k2.d0 wb.m9.6tc.r2s lb.fv.pod.d0 36.g2.1mz.d0 y8.cu.wdm.r2s 112.wi.giv.r2s 160.xy.zp.r2s 6e.fk.1kg.d0 1ew.qr.708.r2s wu.p9.20f.r2s lm.dg.4x2.d0 lg.qs.rd.d0 e9.5w.j7.d0 32.l5.2jd.d0 19o.5d.xx5.r2s bg.xi.6bt.d0 14l.y3.1i1a.r2s 43.d7.32a.d0 8n.wx.pb.d0 jo.7a.k4.d0 1cg.6o.57.r2s xn.ob.1a5n.r2s ez.6n.6do.d0 68.a7.m6.d0 m6.g5.ldl.d0 as.ux.54q.d0 8t.p1.cs.d0 4z.gw.7fr.d0 yi.90.7et.r2s mh.cc.1ll.d0 17t.ys.2v.r2s nr.h4.1a1.d0 8u.vc.s6.d0 5k.tx.i4.d0 ig.97.cy.d0 na.dz.qj.d0 6e.tt.hze.d0 xu.s2.rl.r2s ze.8j.z8.r2s 1gc.ep.l2m.r2s 64.sk.kj.d0 64.91.2a6.d0 as.y8.9t.d0 4n.m6.dw.d0 1f3.rt.f9r.r2s 17g.4h.640.r2s 3d.e3.rj.d0 5e.ap.kmx.d0 ej.yf.k0.d0 mn.mf.18e.d0 la.9m.vr.d0 ai.8v.12j.d0 1fl.d0.e5.r2s gz.61.3be.d0 mk.km.6po.d0 1cm.tg.2wb.r2s n7.fb.2tp.d0 lm.c7.ga.d0 c8.y8.v9.d0 a0.66.10jn.d0 zg.7f.10u.r2s w4.ov.39z.r2s 4i.e8.zk.d0 11i.5u.3yg.r2s k5.v9.do.d0 49.r8.rw.d0 n1.jk.l7.d0 2t.mf.k5.d0 1cl.94.np.r2s e1.4c.hb.d0 k0.sv.1x7.d0 1bm.vx.my.r2s 12g.5s.55.r2s ga.53.rq.d0 16i.x4.8o.r2s n7.nc.4b7.d0 1dg.t1.vr6.r2s iv.7m.lbz.d0 ns.ma.t7.d0 83.64.65.d0 12s.4s.cd.r2s li.aw.7b7.d0 8t.8g.1g84.d0 1fv.r0.9j.r2s 18x.4k.i7.r2s it.dv.g.d0 vu.ed.g2.r2s bd.vt.1jk7.d0 aq.wn.fp.d0 hk.71.8q.d0 vb.jo.1m4.r2s 2m.h6.dn.d0 cz.68.25s.d0 6s.v1.19n.d0 nn.oc.5h.d0 1ah.x4.o35.r2s 3r.gz.ge.d0 11p.xi.co.r2s 12f.x3.9b.r2s 2r.j7.w9.d0 ab.52.oq.d0 3k.my.td5.d0 1ha.il.1c.r2s 189.56.qa.r2s b9.5b.2r1.d0 yh.uk.14.r2s mc.az.ce.d0 58.9j.jj.d0 vh.mz.67.r2s xn.9m.1j.r2s 16l.3x.j.r2s hq.5h.24.d0 58.dj.s6b.d0 gg.vg.vzm.d0 c0.dc.1byd.d0 14y.s8.q1p.r2s 1ak.dn.1qbg.r2s 1b5.k5.kwz.r2s 13l.p2.11ii.r2s kd.k5.13d2.d0 87.he.1lx2.d0 149.b9.12l5.r2s ew.ao.qlf.d0 q6.jd.h3t.x1e 8b.nc.rbn.d0 1av.sn.lf8.r2s 1dq.g2.10lv.r2s bf.ty.15k1.d0 dd.f8.1qih.d0 12t.r8.fvf.r2s cn.ao.143x.d0 hf.ii.vsf.d0 bd.p6.1huk.d0 11v.pt.wcn.r2s 80.ex.175o.d0 g2.e6.1909.d0 9o.9w.zuy.d0 ge.on.zu8.d0 ez.q2.rj4.d0 6x.lm.evz.d0 10g.nf.kqj.r2s f8.eg.12aj.d0 1cu.fy.xxu.r2s 1bb.aw.w8h.r2s 1ai.bg.u4h.r2s eg.r0.16xn.d0 14h.8n.104g.r2s zx.ig.sbh.r2s 1bh.l8.y8y.r2s xl.kh.1302.r2s g5.cv.19ql.d0 122.gb.18yg.r2s 80.g7.cf9.d0 gl.u7.1369.d0 13q.rc.153n.r2s 107.oh.11ao.r2s 10x.j0.1cbq.r2s dw.py.15q9.d0 7z.og.rzw.d0 fb.d1.tfs.d0 14z.dp.kib.r2s 7p.iz.z2t.d0 6f.h1.quj.d0 163.c3.1q1a.r2s r5.bz.1esu.x1e 15g.qv.179v.r2s 19a.tl.15oz.r2s 18l.b1.j29.r2s 1bf.gy.tos.r2s h9.p4.z9a.d0 14x.u7.19gt.r2s 15g.ct.yy6.r2s bf.qi.1iln.d0 i9.hp.cnj.d0 104.qp.m1s.r2s bp.ef.16xp.d0 1av.nr.kg4.r2s ah.a8.jkc.d0 d0.dl.pf4.d0 bp.bq.5yp6.ds rr.ua.31wy.x s6.8m.xde.x s7.uo.23fa.x su.sw.psm.x te.fg.2rro.x1l r5.vp.63xi.x 1au.ml.bzou.r2s qr.r7.2fn0.x13 sm.m3.debw.x1c hy.7o.xkc.dt s7.dp.1jaa.x15 rj.fe.8gi8.x1b r9.bn.6uh2.xz zg.uc.17fw.r2d 10j.ko.852.r2n qd.hv.4jqg.x14 178.8b.lu4.r2s xb.dv.20oy.r1v i5.jq.1o82.ds qv.iv.b09k.x1j qe.s7.1fou.x 18b.d9.agww.r2d qg.bb.18va.x 1d3.jw.rxk.r20 jk.rv.2oww.dg j4.ay.6jdc.dv ta.rv.kr8.x tw.i5.1n3s.x tg.c1.bdg.x q3.cp.1ptk.x jf.mk.3n90.d8 r9.7k.jjc.x h9.bn.258k.du ps.mp.3y4y.x sd.d6.2qgg.x1q 18v.94.17s4.r2s se.ro.2n50.x1j pr.em.voa.x tz.o3.3fpq.x wi.de.lci.r2s 1fh.bp.457.r2s os.kc.hh8i.x tw.7o.ay42.x ro.zy.0.x pt.6v.0.x u4.tw.0.x ut.lg.0.x pb.t4.0.x qv.aj.0.x1e sf.36.0.x cl.vo.1wc.d0";
const DT0 = "0Dqrs,w1jk 1Drrs,L1jk 2Dq2bc 3Do3uw,A3uw,M3uw,!3uw,%rs 4Dt2jo,F19u,K19u,P4mo,!334 5Dp2p8,qrs,Urs,!2p8,#2p8,%2p8 6Dqrs,w2bc,O1jk,Vrs,Xrs,!1jk 7Dprs,srs,udw,Brs,Grs,P1jk,!rs 8Drrs,urs,yrs,Edw,I1jk,#rs 9Dz5eg,O5eg,!5eg,#5eg,$5eg,%5eg aDsa6o,I2jo,R2p8,X2p8 bDAa6o,S7ps cDU1xg,#3uw dDt1xg,U1xg eDqdw,Ers,Ors,$rs fDqrs,t1xg,F1xg,R3uw gDt1jk,F2jo,Lrs,U1jk hDJ2jo,R1xg,%1jk iDz1xg,Ddw,G1jk,I1jk,M15o jDqrs,s15o,t1jk,C1xg,!dw kDI1xg,O1xg,W1xg lDGa6o mDM2p8,!2p8 nDs1jk,y334 oDU1xg,!3uw pDwdw,E2p8,M104 qD!1xg rDwrs,L1xg,Ors,X1xg,%15o sDO1xg,%1xg tDqdw,Fdw,Irs,Uyq,%dw uDqrs,w15o,Frs,I15o,U2p8 vDqyq,Cyq,!15o wDwrs,%rs xDq1xg,B1xg,E1xg,M2jo,R2p8,Y5eg,!2p8,$15o yDw1xg,I2jo,R3uw,U15o,!50k zDE1xg,O1xg,!1xg 10Dt2jo,J2jo,O2p8,Qrs 11Dt3uw,C1xg,O1xg 12Dz2bc,O15o,Z15o 13Do5eg,S5eg,)5eg 14Dq2jo,I668,Q31q,Srs,Z2p8 15DP7ps 16DA3uw,N1xg,Y3uw,Zrs 17DN1xg,O1xg,Y3uw 18DGrs,O1xg,!3uw 19Dsrs,trs,L15o,M3uw,N3uw,Rdw,Wku,$3uw 1aDO7ps 1bDL15o,M15o,O3uw 1cDo3uw,s5p,w1xg,C3uw,F37,L2jo,S2p8,Y5eg,(2p8 1dDq1xg,C1xg,O1xg,#1xg 1eDs1mm,zdw,Ors,Q5p,R5p,Zrs 1fDr15o,H2bc,P15o,Xdw,!15o 1gDt1jk,Frs,U15o,%rs 1hDwrs,S1jk,!rs,%rs 1iDqdw,Drs,R1jk,Z1jk 1jDtdw,Grs,Urs,%rs 1kDqdw,Ers,Ors,$dw 1lDo1xg,A3uw,N1xg,Z3uw 1mDtrs,xdw,yrs,Idw,Nyq,Qyq,Uyq,Wyq,Y24e,%yq 1nDoyq,Ayq,Irs,Nyq,Yyq 1oDq15o,x3uw,R3uw,Tdw,%3uw 1pDF1xg,U2p8,%2p8 1qDtrs,D1xg,Ors 1rDq2jo,Srs,%2w6 1sDZdw,%1xg 1tDF1xg 1uDq1jk,t6y,C1jk,Ldw,O1xg,!dw,$dw,%dw 1vDxrs,C1xg,Pdw,Uyq,Vku 1wDvdw,Ayq,Iyq,Oyq,Qdw,Zdw,!dw 1xDq3uw,x3uw,H3uw,L3uw,U3uw,X3uw,&3uw,)3uw 1yDz3uw,R3uw,X3uw 1zDt1xg,L3uw,R1xg,X1xg 20Dqrs,y1xg,A3uw,Fdw,M1xg,Y1xg,#rs 21Do3uw,A1xg,Jrs,M1xg,Ndw,Vrs,Y1xg 22Do334,q15o,A15o,Crs,E1gs,N15o,Yrs,Z1xg 23DArs,Crs,H2bc,I3xo,Vwe,Wwe 24DA15o,L1xg,Odw,Sdw,Udw,W1xg,!af 25Dr1jk,Crs,Onm,Rrs,Snm,Vnm,!hd,$hd 26Dt1xg,z3uw,F3uw,L1xg,R2jo 27DOrs,!5eg 28Du1jk,!rs 29Dq1jk,yrs,C3uw,O1xg,!1xg 2aDs15o,F15o,Ors,%rs 2bDudw,Fes,Idw,Xdw,!dw 2cDwe1k,!99c 2dDp28k,F3uw,O5eg,X2p8,!3uw 2eDrrs,Crs,O1xg,V5eg 2fDu1xg,Qrs,$1xg 2gDP2p8 2hD$2p8 2iDq2w6,t2w6,C3uw,N53c,!5eg 2jDq2jo,C3uw,Fdw,O3uw,Xdw,!3uw 2kDq2jo,C2jo,N2jo,Xdw,Z2p8 2lDO2p8,Srs,Xrs 2mDt1xg,F1xg,Ydw 2nDqrs,wrs,Irs,U15o 2oDtrs,wdw,zrs,Krs,Trs,Udw,!rs 2pDtrs,zdw,Drs,Idw,Rdw,Urs,%dw 2qDqrs,w15o,Crs,Odw,$dw 2rDt3uw,C2bc,E1xg,Frs,G1xg,K1xg,O1xg,U1xg,Xrs,!1xg,#3uw 2sDq1xg,w48s,Cdw,R48s,!1xg,$2bc,%1xg 2tDs1xg,z1xg,C1xg,J1xg,O1xg,U2bc,!1xg,%1xg 2uDO3uw,Zrs,!rs,#rs,$rs,%rs 2vDY1jk 2wDrrs,trs,Rrs,!1xg 2xDw1jk,Q1xg 2yDOrs,V1xg,%dw 2zDqrs,Krs,N334,Xrs,Y2ia 30Dors,p1jk,B1jk,M1xg,Rdw,X1jk 31Dors,trs,urs,Frs,I18g,S15o,Z15o,%rs 32Dsrs,Ers 33Dqdw,Ddw,Rdw,Zdw 34Dqdw,Edw,Odw,$dw 35DCyq,F1xg,O1xg,R2w6,!5sc 36Dt28k,C28k,R3uw,#3uw 37Dp15o,C15o,Frs,O3uw,X3uw 38Dq2jo,z4h4,X1jk,Y1jk 39Dq53c,G1jk,Ldw 3aDR15o,X2p8 3bDq1xg,E1xg,M2jo,Y5eg 3cDq1xg,N1xg,!1xg 3dDR2p8,%2p8 3eDFa6o,Urs,!rs,%7ps 3fDs2jo,G2jo,O15o,X3uw,!15o 3gDJ2jo,$3uw 3hDL1xg,!3uw 3iDt4s8 3jDt3uw 3kDq1xg,C1xg,X1xg,!1xg 3lDz15o,Crs,R2p8,!1xg 3mDC1jk,O2p8,%1xg 3nDM1xg 3oDOdw,U15o 3pDNrs,Srs 3qDpdw,v15o,K2bc,O2bc 3rDrrs,F15o,Krs,Mrs,Qrs,Urs,%15o 3sDq1xg,trs,Chd,E15o,Z15o 3tDsdw,zrs,Crs,Mhd 3uDUdw,$1xg 3vDBrs,Jrs,Kdw 3wDsrs,wdw,Gdw,Urs 3xDU15o,Yrs 3yDz3uw,C5eg,N5eg,Z5eg 3zDw7ps,E3uw,R3uw,$3uw 40DH1xg,I1xg,O7ps,!7ps 41DQ7ps,Y1jk 42Dp14a,C19u,R334,Srs,X1jk 43DC1jk,R334,&1xg 44Dt1jk,Ext,Frs,Pasw 45Dquk,J1xg,O2p8,!2p8 46Dp1jk,qrs,A1jk,O1jk,!2p8 47Do1xg,w668,Drs,O1xg,!1xg 48DB1xg,E1xg,Srs,U1xg,Y2p8,&2p8 49Do1xg,M1xg,R6y0 4aDN3uw 4bDFrs,Z1xg 4cDNrs,P177 4dDs3uw,D3uw,R5eg 4eDr1xg,C2jo,O2p8,R2p8 4fDErs,Jrs,O2p8,$2p8 4gDq1jk,Yrs 4hDprs,Bdw,Gdw,Odw 4iDxrs,Nrs 4jDrdw,x15o,zrs,C8c,F15o,I1e0,O1jk,X15o,!dw 4kDzdw,O2jo,!3uw 4lDR1rw,!3uw 4mDu2jo,Drs,Qdw,X2p8 4nDIrs,Mrs,Q3uw 4oDt15o,y1jk,Urs,Zrs 4pDors,Ars,Mrs,Yrs 4qD#dw,$dw,%rs 4rDB1jk,Drs,G1jk,O2jo,!5eg 4sDv15o,Fdw,Idw,O6y,U1xg 4tDBrs,Crs,Drs 4uDy1xg,A1xg,Z3uw 4vDO1xg,$5eg 4wDGrs,X3uw 4xDFrs,Grs,M20c 4yDO2p8 4zDR1xg 50Dy53c,F5eg,O83o,%5eg 51Dq3uw,sdw,tdw,y2jo,F3uw,O3uw,!3uw 52Dp1xg,q1xg,w6bs,I1xg,O1xg,!1xg 53Dp4h4,q5pk,O5eg,P5eg,X3uw,!d48 54Du2jo,v2jo,w2jo,y2jo,W2p8 55Dp2jo,O5eg,$3uw 56Dtrs,B3uw,G460,T1xg 57DA1xg,X7ps 58DP7ps 59DC3uw,O1xg,P1xg 5aDIrs,R15o,Srs,Wrs,Zrs,!rs,#rs,$dw 5bDN3uw 5cDrdw,sdw,tdw,vdw,wdw,Adw,Bdw,Cdw,Ddw,Edw,Ndw,O1jk,Pdw,Qdw,Rdw,Zdw,!2bc 5dDqrs,rdw,tp0,Bdw,Cdw,Ddw,Ers,Gdw,H104,Odw,Pdw,Qdw,R1jk,Zdw,#dw,$dw,%dw 5eDsdw,udw,vdw,wdw,Bmx,Dmx,Gmx,Jmx,Omx,Q19u,Tmx,Wmx,Y1cm,$ob 5fDU1xg,%rs 5gDua6o,X2p8 5hDsrs,u2jo,w1xg,Jd7,Rrs,Y3uw 5iDu1xg,K3uw,L3uw 5jDo1xg,A1cm,B1xg,C1xg,H2p8,M1cm,N1xg,Q1xg,Z4mo 5kDM1cm,N1xg,O5eg,Ya14 5lDq2jo,u1xg,x1xg,zrs,E1xg,L1xg,N2w6,Urs,!1xg 5mDzdw,Adw,Zrs 5nDtrs,Urs 5oDsrs,Grs 5pDs1jk,O15o,#7ps 5qDxrs,Ldw,Z7ps 5rDD668,Qdw,%rs 5sDq7ps,xrs,)1xg 5tDw2jo,Brs,Z2p8 5uDM53c 5vDs2jo,v2bc,B53c,D2bc,O3uw,Y3uw 5wDw1jk,E2jo,Q58w,Z2p8 5xDu15o,v15o,B2jo,O2p8,Y2p8 5yDq2p8,trs,x2bc,A2p8,Irs,M2p8,Y3h0 5zDr1xg,udw,A1xg,T2p8,!2p8 60Dq28k,A3uw,Cm8,$1xg 61Do2p8,q1jk,tdw,A3h0,M3uw,N15o,Qrs,Wrs,Y3uw 62Dwrs,zrs,E2p8,R2p8,Z2p8 63Dp1xg,A1xg,Grs,M1xg,!1xg 64DIdw,Ors,Rdw 65Do3uw,B3uw,M1xg 66Dudw,vrs,Nrs,%dw 67Dodw,Odw,%15o 68Dp1jk,I1xg,J1xg,R5eg 69Dq53c,C2jo,O2p8 6aDu15o,F15o,O3uw,%3uw 6bDp3uw,t1xg,F3uw,P3uw,#3uw 6cDD1jk,I1xg,Y2p8 6dDQrs,&2p8 6eDq1e0,u2jo,xku,z2jo,B1xg,Em8,O2p8,$2p8 6fDors,Crs,R2p8,!2p8 6gDM2jo,Z2p8 6hDt1jk,zdw,Drs,Rrs,Urs,!rs 6iDqrs,Crs 6jDCrs,Pdw,!dw 6kD!1xg 6lDv2jo,M2jo,O5k,!3uw 6mDC2jo,Q1xg 6nDP15o,!2p8 6oDz1xg,L1xg 6pDr28k,Rdw,Sdw 6qDpdw,z1jk,Odw 6rDq3uw 6sDt15o,Crs,R15o 6tDGrs,Qrs,Xrs 6uDv15o,C15o,H19u 6vDBku,Iku,Odw,Rdw,Ydw,!dw 6wDqku,Nku,!ku 6xDw3uw,P2p8,X1jk,!2p8 6yDA2p8,Fdw,Idw,M2p8,X1xg,Z2p8 6zDF15o,Hrs,I1rw,R2p8,%2p8 70Dx19u,F19u,O5eg 71Dx9q,Ai2,E6y,Q2p8,Vdw 72D#3uw 73Dprs,Brs,Irs,N2p8,Wrs,!3uw 74Ds1jk,Cyq,Irs,#5sc 75Dq2jo,wrs,Brs,Hrs,Ors,R1jk,!15o 76Dq1xg,F1xg,S2p8,(2p8,)rs 77Dq1xg,tm8,B1xg,P1xg,!1xg 78DC334,F208,(18g 79DI1jk,O1xg,#1xg 7aDodw,Edw,Idw,Urs 7bDxdw,Wrs,!dw 7cDqyq,tyq,w1xg,x6y,Cyq,F3mk,I3mk,O1qi,R1qi,U3fm,Xyq,!yq,%1w2 7dDq2jo,v1xg,y1xg,C1xg,H1xg,I2jo,O2p8,X2jo 7eDq334,y2bc,E1xg,I1xg,O1xg,R1p4,X1p4,!1p4,%1p4 7fDo1xg,C1xg,M2p8,P6y,Yll,Zll,!ll,#lk,$ll,%ll,&as,(as 7gDo28k,tb4,Ars,B1jk,Ydw 7hDP1jk,Zrs 7iDsdw,Cdw,Idw,Qdw,!dw,$dw 7jDtdw,Edw,Odw,Rdw,Zdw 7kDt7hg 7lDt2jo,z2jo,J1xg 7mDq53c 7nDB3uw,N3uw,Y3uw 7oDqrs,Brs,P2jo,!2p8 7pDq15o,D15o,N15o,Z15o 7qDsdw,vrs,Hdw,Jdw,T1jk 7rDM2jo 7sDq2jo,O1xg,#1xg 7tDurs,Ars,Drs,H2jo,Rrs 7uDFxh,Qrs,$276 7vDq2bc,z1jk,I7bw,Ors,R4jw,!2p8 7wDu15o,L53c,O6k4 7xDw2jo,I2jo,J1jk 7yDrdw,tdw,Qdw,Rdw 7zDE6y,M2bc,#15o 80DX2bc,Y1e 81DJ6y,Y1xg 82Dx1xg,C3uw,P1cm,Q1cm,!1xg 83Dt19u,u19u,E1xg,N2jo,%1xg 84Dp15o,rrs,D15o,Z1jk 85Dzrs,E1jk,Xdw 86Dprt,Grs,Ors 87Dqdw,Jdw,Ldw,#rs 88Ds6y,t15o,I2jo,V2p8 89DG15o,Q1jk,R15o,Xrs 8aDrrs,ydw,Drs,Nrs,Qrs,$rs 8bDq2jo,zdw,B2jo,O2p8,Z1jk,(dw 8cDx15o,A2jo,M2jo,R5k,Z2p8 8dDp1xg,A2jo,N2jo 8eDq1xg,C1xg,P1xg,$1jk 8fDq15o,C334,$rs 8gD%1xg 8hDt3uw,Irs,J1xg,T1xg 8iDqjg,C1xg,L1rw,Z2p8 8jDtrs,R15o 8kDq1xg,Idw,P7ps 8lDN3uw 8mDy15o,Crs,Rrs,Zdw 8nDMrs,Prs 8oDzrs,Edw,Udw,Xrs,%dw 8pDvrs,Edw,Nrs,Vdw 8qDOdw,%15o 8rDNdw,%15o 8sDq4bk,C3uw,L2jo,O3uw,V438,!438 8tDq53c,C3uw,O5eg,!3uw 8uDtrs,urs,C4h4,O4mo,!3uw 8vDq2p8,A2p8 8wDB1xg,F1xg,Hrs,Qdw,Srs 8xDJ1jk,Qrs,Srs,Tdw,Zrs 8yDFrs,N1xg 8zDA15o,!15o 90Drrs,S1jk 91Dz1xg,D1xg,Q3uw,!3uw 92DCrs,O1xg,Rrs,W15o,%3uw 93Dt1xg,E1xg,(2p8 94Dq1xg,wrs,C3uw,M2jo,O2p8,Y5eg,!2p8 95Dq3uw,zrs,C3uw,Fdw,O3uw,!3uw,%rs,&15o 96DI2jo,O2p8,R3uw,!5eg 97Dq1xg,!41u,#ob,$ob 98Dq1xg,S1xg,$1jk 99DY5eg 9aDq2jo,C2jo,O15o 9bDo28k,B2jo 9cDw1xg,%2p8 9dDprs,Gdw,I15o,Ndw 9eDtrs,zdw,Cdw,G53c,Qrs,U1xg,%rs 9fDq53c,N3uw 9gDqdw,B4mo,O1jk,V15o 9hDB6y,Gyq,K3uw,O1jk,R1xg,!1jk 9iDtdw,A6y,H1jk,Urs,$3uw 9jDCrs,Lrs,Prs,Urs,Wdw,!rs 9kDtrs,Cdw,Mdw,Srs,Xrs 9lDBrs,Ers 9mDprs,q15o,B1xg,I1xg,Ors,Q15o,!rs,$15o 9nDy53c,O2p8,Vrs 9oDxrs,Ars,Bdw,Ers,N15o,Rt6,Udw,Z2p8 9pDy2bc,!rs 9qDH1jk 9rDyrs,Gdw,%dw 9sDo2p8,u15o,A2p8,M3h0,Y3h0 9tDp1xg,A1xg,M1xg,Y1xg 9uDurs,Grs,Srs,Y5eg 9vDqrs,N3uw 9wDM3uw,)dw 9xDwrs,J2jo 9yDA2bc,U1xg 9zDwrs,Mrs,Ors,Zrs a0Dq1xg,C1xg,O2p8,!2p8 a1DCrs,R15o,#15o a2DO1xg a3Dwrs,B2bc,C3uw,!1jk a4DJ1jk,O1jk a5DSrs,U1jk a6DZ2bc a7DFrs,Grs,!rs a8DOrs,X15o a9Dtrs,!rs aaDrrs,srs,Nv9,Qv9,Tv9,Wv9 abDr15o,t15o,wrs,Brs,Crs acDsdw,tdw,udw,B15o,!ku adDUku,Y15o aeDIrs,Nrs afDArs,Rdw,Zdw agDohd,prs,qrs,thd,whd,Ahd,Dhd,Zrs,%334 ahDz15o,Grs,R15o,!2p8 aiDs53c ajDw2bc,F2p8,U2p8,Ydw akDp1xg,C1xg,X1xg,%1xg alDQ2bc,Rrs,Z334 amDz2s,F2bc,N1xg,Z1gs anDtrs,z2s,P1xg,Q1xg aoDN1jk apDq1xg,r1xg,s2jo,z1xg,D53c,I1xg,T2p8,U5eg,!2p8 aqDo1xg,r3h0,s1jk,tdw,I2jo,Mdw,O1xg arDq1jk,sdw,v1xg,Bdw,C1jk,O1xg asDqrs,C1jk,Drs,E104,O1jk,!334 atDprs,y6y,Brs,Ors,U2p8,#rs,%1xg auDqrs,Drs,Urs,&2p8 avDprs,Brs,Prs,Zrs awDtrs,Idw,Odw,Vdw axDzdw,B15o,Xdw ayDp1xg,q1jk,Bdw,Fdw,Hdw,Ndw,Qrs,X1xg azDvrs,zrs,C1xg,Ers,Gdw,Idw,Ndw,Qrs,Rku,Xrs b0Dt1xg,u1jk,Hdw,Ndw,!dw b1DI1xg,R3uw b2Dw2p8,S1xg b3Du1xg,Pdw,$1xg b4Dpdw,qdw,rrs,srs,tdw,urs,vdw,wdw,xrs,ydw,zdw,A6y,B6y,Cdw,D6y,Edw,Fdw,Gdw,Hdw,Idw,Jdw,Kdw,Ldw,Mdw,Nfa,Ofa,Pfa,Qfa,Rfa,Sfa,Tfa,Ufa,Vfa,Wfa,Xfa,Yfa,Zfa,!fa,#fa,$fa,%fa,&fa,(fa,)6y b5Doyq,Ayq,Irs,Nyq,Yyq b6Dwrs,Ddw,Jdw,Qdw,Srs,!rs,$rs b7Dqdw,Ers,Fdw,Ors,Wdw,Xrs,!dw,$dw,)dw b8Dz2p8,!dw b9Dq1jk,vrs,Urs baDI15o,Ors,!rs bbD!2p8 bcDq3mk,w1xg,Cyq,Fyq,Grs,O1xg,W1xg,Yrs,%rs bdDt1jk,w3uw,z1mc beDU1xg,Xdw,#dw,%1xg bfDwdw,Jdw,Xrs bgDz2jo,E2jo,P1xg,X1xg,!1xg bhDz2jo,L3uw,U3uw biDFrs,I1rw,R3uw,%15o bjDu3uw,A1jk,Frs,R2p8 bkD#334 blDD1jk,Ldw,P15o bmD%asw bnDY5o6,#1xg boDR2p8,%2p8 bpDr438,Cfa0 bqDw53c,x53c brDq2bc,r6t,C104,I1jk,R15o,T15o,X15o bsDsrs,x334 btDqrs,rrs,yrs,zdw,Ars,Ers,J15o,N15o,Qrs,Urs,Vrs,Y15o,%rs buDudw,vdw,wrs,P1jk,Vdw,Wdw,!1jk bvDsdw,trs,Kdw,Ndw,Ors bwDp2jo,udw,x25s,Oyq,R2w6,%3uw bxDq2jo,Cdw,D1jk,O2p8,!2p8 byDs1xg,y2jo,z2jo,O2p8 bzDsdw,yrs,C334,E53c,Ohd,Rhd,W1xg c0DGrs,Idw,Rrs,Trs,!rs c1Dt5k,udw,x5k,Adw,Ers,Ors,W6y c2DE1xg c3Dtrs,udw,vdw,Brs,Srs,Trs,Udw c4DIdw,!2p8 c5Dudw,Ars,Cdw,Gdw,Irs c6Dqdw,tdw,C6y,Hku,Qku,Rdw,%ku c7Dsku,Eku,Odw,Qku,Zdw,$ku c8Dsdw,w6y,Edw,G6y,Qku,Z6y,$ku c9Dq1jk,z15o,C25s,R3uw,!3uw caDJ2jo,X2p8,)1jk cbDqrs,z2jo,F2jo,Oob ccDryq,tyq,v1xg,x1xg,Fyq cdDo1cm,ryq,K1cm,Yku,#dw ceDI1xg,M1xg,Tdw cfDq2bc,C1xg,O2p8,Z1xg cgDz1jk,C1xg,R24e,!1xg chDq1xg,t1xg,Jrs,!1xg ciDp1xg,t15o,u15o,L2jo,O3uw cjDw2jo,I2bc,R1xg,Xrs ckDq1xg,L3uw,X1jk clDI17i,N8c,O8c,P8c,Q8c,R8c,S8c,T8c,U8c,V8c,W8c,Y8c,Zgo,!8c,#8c,$8c,%m8,&8c,(go,)go cmDIdw,J1jk,V24e,W6y,X6y,Y6y,Z6y,!6y,#6y,$6y,%6y,&6y,(6y,)6y cnDHrs,N8c,O8c,P8c,Q8c,R8c,S8c,T8c,U8c,V8c,W8c,X8c,Ygo,Z8c,!8c,#go,$8c,%m8,&8c coDphd,qdw,thd,A3h,B3h,C3h,D3h,E3h,F3h,G3h,H127,I3h,J3h,K3h,L3h,M7n,N7n,Osh,P7n,Q7n,R7n,S7n,T7n,U7n,V7n,W7n,X7n,Yg7,Zg7,!2kk,#yq cpDodf,q14p,z149,Brs,F1rw,Mrs,Rrs,V104,!rs,%dw cqDBaj,E1do,On5,Prs,Qrs,%1xg crDEtv,Gbt0 csDR83o ctDx3uw cuDw2jo,Crs,Idw,R2bc cvDB3uw cwDM1xg,N1xg cxDR2bc cyDr15o,Crs,Eyq,Rrs,%rs czDx1jk,Kdw,!dw d0DU1xg,Y5mf d1DW5eg d2DU3uw d3D%2p8 d4DS5eg,Z2p8,%2p8 d5Dq2jo,C2bc,M2jo,Rrs,W2jo d6DV2p8,%2p8 d7DC15o,%rs d8Drrs,w1jk,Cyq,E1yu,H2jo,Irs,N3ny,Oyq,!3ny d9Dsdw,wrs,xrs,Oyq,!2p8,%2bc daDzyq,Iyq,Uyq dbDOrs,Zrs dcDC1xg ddDDrs,Urs deDIrs,Qdw,Rdw dfD%1jk dgDwdw,Ddw,Urs dhDv3uw,Lrs diDtsh,wrs,D2xk djDo3uw,C1xg,K1xg,O3uw,%dw dkDp3uw,ydw,Byq,C1cm,G1xg,O15o dlDw1xg,H1xg,U1xg,Z1xg dmDo3uw,v1xg,z2p8,A1xg,B7ps,E2p8,G2p8,I2p8,O2p8,W2p8 dnDo28k,q2jo,zrs,J3uw,Q1xg,S5sc,V2p8,W5eg,Y3uw doDo57i,phd,qhd,Brs,O3uw,Q2p8,R5sc,!15o dpDu2bc,G2jo,Odw,S2p8,Zdw,!dw dqDA2bc,Vrs drDwrs,Jrs dsDt4mo,Frs,J3uw dtDu1jk,v334,Frs,Prs duDr5eg dvDVrs,#2p8 dwDU1xg dxDU3uw dyD!334 dzDsrs,w3uw,C5eg,M5eg,S5eg,X5eg,Y99c e0DJ1xg,P2p8,Z5eg e1DI6y,Jdw,R1jk,#1xg e2DIrs,O15o e3D%rs,)rs e4Dq3uw,B3uw,Idw,M3uw,Z3uw e5Ds3uw,C3uw,O3uw,!3uw e6Dw2bc,z1jk,J2jo,Q83o e7Dodw,pdw,sdw,tdw,udw,xdw,Adw,Edw,Fdw,Ndw,Qrs,Wdw,!dw,$dw e8Doku,udw,xdw,Bdw,Ddw,Rrs,Udw,Wyq e9Dxrs,zdw,Fdw,Odw,Rdw,Udw,Wdw,Zdw eaDq6y,yrs,Cdw,Ers,Fdw,I8c,Jdw,Ors,Trs,Xrs,!dw,%rs ebDprs,vrs,zdw,B1jk,Hdw,Ors,Q6y,Xrs,Zrs ecDo5k,u6y,ydw,Adw,I46,J2bc,Ndw,Qrs,V8c,Xdw edDy1xg,S1xg,%1jk eeDxzm,I10d,T22l efDD15o,W15o,#15o egDZ1xg ehDF2p8,I2p8,#2p8 eiDB2p8,Drs,Jdw ejDOrs,X1cm,%1cm ekAql,s8,t3,wp,x4,y1,zt,Ac,B7,Ch,Es,Fw,G2,Ix,J1,O20,R8,U11,V3,W7,X3,Z8,!33,#2v,$o,%1u,&3,(a,)1j elAqh,s7,t3,wk,x4,y1,zo,Aa,B5,Cd,En,Fq,G2,Iq,J1,O1n,R6,Uu,V2,W5,X3,Z6,!2i,#2c,$j,%1h,&2,(8,)19 emAqi,ty,ud,wj,zh,A3,B3,Cu,D3,E3,Fd,G6,H3,Id,J1,K6,L4,O7,Ry,X11,Y3,Z3,!z,#3,$3,%d,&3,(3,)n enAqi,tw,ud,wi,zg,A3,B3,Cs,D3,E3,Fc,G6,H3,Id,J1,K6,L4,O6,Rw,Xz,Y3,Z3,!x,#2,$3,%c,&3,(3,)m eoAtl,z2j,J15,L1i,R1y,X3g,!g,)1e epAof,p8,qf,r3,s4,wj,xe,Bt,C8,D4,E8,F4,Ge,H6,I8,Jc,Ma,R4,Sn,T4,V6,X6,Y1j,Z4,#2,$e,%c,&c,(8,)2 eqAod,p8,qe,r3,s4,wh,xd,Br,C8,D4,E8,F4,Gd,H6,I8,Jb,M9,R4,Sl,T4,V6,X6,Y1g,Z4,#2,$d,%b,&b,(8,)2 erAp2,qs,rk,s2,t2,u2,v2,wb,x2,y1,z1,B1,C3,D2,Ek,F9,G9,H4,I4,J2,K2,O11,Pu,Sb,Ym,!9,)13 esAop,q3c,r2,s9,t1z,w1c,z4,Cb,D2i,Fq,I1h,J4,L9,O3y,Qm,R1s,X18,Y3o,!2x,$13,%m,)9 etAob,q1h,r1,s4,tw,wl,z2,C5,D14,Fc,In,J2,L4,O1r,Qa,Rs,Xj,Y1n,!1b,$i,%a,)4 euAo8,p8,q8,r8,s8,t8,u8,v9,w8,x8,y8,zf,Ad,B8,C8,Db,E9,F8,Gf,H9,If,Jf,K8,Lg,Pb,Qb,Rb,Sb,Ti,Ub,Vb,Wb,Xb,Y8,Z8,!8,#8,$s,%8,&8,(8,)8 evAo7,p7,q7,r7,s7,t7,u7,v7,w7,x7,y6,zc,Ab,B7,C7,D9,E7,F7,Gc,H7,Ic,Jc,K6,Ld,P9,Q9,R9,S9,Te,U9,V9,W9,X9,Y6,Z6,!6,#6,$n,%6,&6,(6,)6 ewAp2,q6,r9,s6,t6,u2,v2,w2,x6,y6,z4,A9,B2,C6,D4,E2,Fb,Gl,H6,Id,Ja,K2,N5,Oq,P2,Q5,R2,S4,T2,U5,Vh,W2,X4,Zf,!2,#d,$f,%6,&9,(2,)o exAp2,q5,r9,s5,t5,u2,v2,w2,x5,y5,z4,A9,B2,C5,D4,E2,Fb,Gk,H5,Id,Ja,K2,N5,Op,P2,Q5,R2,S4,T2,U5,Vg,W2,X4,Ze,!2,#d,$e,%5,&9,(2,)n eyApg,s2r,t14,ui,v24,w1l,x11,yi,z1o,A9,B1b,C25,Dz,E8,Fc,G8,H15,I8,Jc,K8,L25,M8,N37,O12,R34,Tr,W16,X1t,Z37,!25,$12 ezAp3,sl,t8,u4,vg,wc,x8,y4,zc,A2,Ba,Cg,D7,E2,F2,G2,H8,I2,J2,K2,Lg,M2,No,O8,Rn,T5,W9,Xd,Zo,!g,$8 f0Aoo,r1,se,w7,xc,Cc,E9,F2,Gc,I8,Jd,Nb,Oh,P1,R3,S5,Uj,Vc,Wv,X3,Y6,Zq,!k,$3,%o,)a f1Aqf,rd,tq,u1m,ws,zn,Cf,Fc,Ga,H1r,If,J2,K6,L2,Of,R1v,Uf,Xa,!p,$a,%1t,)f f2Aqf,rd,tp,u1m,wr,zn,Cf,Fc,Ga,H1q,If,J2,K6,L2,Oe,R1u,Ue,Xa,!p,$a,%1s,)e f3Ao6,p6,q7q,r5,s5,uu,vr,w6,Aj,B1x,Cb,D5,E6,P1i,Rr,S5,!b,%g,&8,(27,)r f4Ao5,p5,q6a,r4,s4,uo,vm,w5,Ag,B1k,C9,D4,E5,P18,Rm,S4,!9,%d,&7,(1s,)m f5Ao1q,q1u,t6,u1b,z6,D1q,O1b,Z1b,)1k f6Ao16,q19,t4,uw,z4,D16,Ow,Zw,)12 f7Aot,q17,rt,A1l,Bt,Ce,D7,F2,M1l,R6,Uf,Y37,Z6 f8Aon,qz,rn,A1b,Bn,Cc,D6,F2,M1b,R5,Uc,Y2l,Z5 f9Ao12,p4,q1,r1,s1,t1,u1,v1,w1,x1,y1,z4,A12,B2,Ch,Dj,E3,Fd,G7,H4,I4,J3,K3,L3,M15,N3,O3,P3,Q3,Rf,S3,T3,U3,V3,W3,X3,Y15,Z3,!3,#7,$3,%7,&3,(3 faAoy,p3,q1,t1,w1,x1,y1,z4,Ay,B1,Cf,Dh,E3,Fc,G6,H3,I3,J3,K3,L3,M11,N3,O3,P3,Q3,Rd,S3,T3,U3,V3,W3,X3,Y11,Z3,!3,#6,$3,%6,&3,(3 fbAo2,p2,q4,r2,s2,tt,u2,v2,w6,x2,y2,z2,Ac,B2,C6,Dm,E2,F2,G1l,Hm,I2,J1c,K2,L2,M6,N4,O6,P8,Q2,Ra,S2,T1,Ur,V2,W2,X1,Y6,Z4,!m,#1,$x,%m,&c,(6,)c fcAo7,qb,r9,t7,u2,v3,wf,x3,y3,z9,Ak,C3,Dk,F5,Gb,H3,I6,Je,K3,L3,Me,N5,Pe,Qb,R4,T2,U2,Vg,W3,X4,Yu,!7,$9,%b,(4,)f fdAu7,y7,zf,Df,E1g,Kt,Of,Qf,Tf,Vf,Z1f,!f,#7,%f feAor,p1y,qb,rb,sb,t12,Ar,Bb,Cm,Db,Eb,F1n,Gb,Ir,M1,N1,O7,P1j,Q1,R1j,S1,T7,U1,V1,Wc,X1,Y1u,Zc,!n,#1j,$1,%18,&c,(1,)7 ffAol,p1k,q9,r9,s9,tu,Al,B9,Ch,D9,E9,F1b,G9,Im,M1,N1,O5,P18,Q1,R18,S1,T5,U1,V1,Wa,X1,Y1h,Za,!i,#18,$1,%10,&a,(1,)5 fgAqg,s8,t1j,C7,D7,E7,F7,Gf,H7,I7,J7,K7,Ln,M7,Nn,O7,P7,Q7,R7,S7,Tn,Uf,V7,W7,X4,Z7,!7,#6,$6,%6,&7,(7,)13 fhAqd,s7,t1b,C6,D6,E6,F6,Gd,H6,I6,J6,K6,Lj,M6,Nj,O6,P6,Q6,R6,S6,Tj,Ud,V6,W6,X3,Z6,!6,#6,$6,%6,&6,(6,)y fiAo5,p9,q9,r1,s9,ti,u9,v9,wg,x2,y1,zd,A5,B1,Ci,D5,E4,F4,G5,Hp,Iz,J5,K1,Lb,Mp,N1,O6,Pp,Q1,Rl,S1,T1,Ue,V1,Wp,X9,Yg,Zt,!y,%u,&1,)8 fjAo5,p9,q9,r1,s9,th,u9,v9,wg,x2,y1,zd,A5,B1,Ci,D5,E4,F4,G5,Hp,Iz,J5,K1,Lb,Mo,N1,O6,Pp,Q1,Rk,S1,T1,Ue,V1,Wp,X9,Yg,Zs,!x,%t,&1,)8 fkAo8,p4,s9,t1,u1,v8,w1,x1,y8,z1,Am,Br,C3,Dd,E1,F1,Gd,H1,I3,Jd,K1,L1,Md,Nh,O1,Qb,R4,Sc,Vc,W9,Yc,Zq,!4,#g,$4,%6,&g,)2 flAw14,C2r,N2r,Qk,!2r,#2r fmAww,C28,N27,Qg,!28,#27 fnAqv,r1,s1,t5,ua,v1,wa,x1,y8,z1,C1g,D1,E1,F1,G1,H1,I1,K1,L1,O1h,P1,Q1,S1,T1,V1,W1,!2e,#g,$g,%p,&1,(1,)9 foAqu,r1,s1,t5,ua,v1,wa,x1,y8,z1,C1f,D1,E1,F1,G1,H1,I1,K1,L1,O1g,Q1,S1,V1,W1,!2c,#g,$g,%p,&1,)9 fpAoe,p7,q15,r7,s7,tl,u7,v7,w1j,x7,y7,z7,Ae,B6,C6,Dk,E6,F6,G23,H6,Ik,J6,K6,L7,N6,O6,P6,Q6,R6,Sk,Td,U6,V6,W6,X6,Ze,#1,$1,%1,&1,(17 fqAo9,p5,qs,r5,s5,te,u5,v5,w12,x5,y5,z5,Aa,B4,C4,De,E4,F4,G1f,H4,Ie,J4,K4,L4,N4,O4,P4,Q4,R4,Se,T9,U4,V4,W4,X4,Z9,#1,$1,%1,&1,(t frAq1u,ts,u3,v4,w3,x3,y2,P7,Q7,Rk,S7,T7,U7,V7,W7,X7,Zb1,!j,#w,$j,%j,&5,(5,)j fsAo1i,p1,q1,rh,s1,t1,u1j,v1,w1,x1,y1,z7,A1i,B1,C1,D1,E1,F1,G1,H1,I1,J1,K1,L1,N2,O2,P2,Q2,R2,S2,T2,U2,V2,W2,X2,Z2,!d,#2,$2,%2,&2,(2 ftAo1i,p1,q1,rh,s1,t1,u1j,v1,w1,x1,y1,z7,A1i,B1,C1,D1,E1,F1,G1,H1,I1,J1,K1,L1,N2,O2,P2,Q2,R2,S2,T2,U2,V2,W2,X2,Z2,!c,#2,$2,%2,&2,(2 fuAp1,q1,r4,s1,t1,u6,v1,w1,x1,y1,zx,B1,C1,D1,E1,F4,Gb,H1,I1,J1,K1,O1,P1,Qe,U3,Yg,!29,#z,%t,&7,)g fvAob,p1,qd,r2,s6,ub,w7,x2,y3,z6,A2,B1,C1,D4,F5,G1,Hb,I8,Mp,N7,O7,Pn,R3,Sy,U2,Vn,X8,Y13,Zb,!a,#n,$6,%d,&n,(6 fwAo9,qa,r1,s5,u9,w6,x2,y2,z5,A1,D4,F4,G1,H9,I6,Ml,N5,O5,Pj,R3,Ss,U2,Vj,X6,Yw,Z9,!8,#j,$5,%b,&j,(5 fxAp20,w3,A20,E10,I3,M20,Z20 fyAp1y,w3,A1y,Ez,I4,M1y,Z1y fzAo8,pf,qs,r5,s1,t1,u1,v1,w1,x1,y1,z6,Ae,B9,C1,D1,E1,F5,G3,H1,I5,J1,Kb,M8,Nc,Oe,Q1,R2,X2,Yi,Z1o,!p,$2,%c g0Aof,p2,r2,sh,v2,wi,y2,zk,A6,B1,Cm,Da,E1,F4,G6,H1,I2,Je,K1,M1,Nb,O2,Qf,R5,Ta,V2,Wd,Y6,Za,!13,$e,&4,(a g1Ao6,p6,q3,r3,s3,t3,u3,v3,w3,x3,y3,z2,A9,B3,C3,D3,E3,Fa,G3,H3,I3,J3,K3,L2,M3,N3,O27,P3,Q3,R3,S3,T3,U3,V3,W3,Xd,Y20,Z3,!3,#3,$3,%3,&3,(3,)3 g2Ap7,q7,r6,s6,ta,u6,v7,w7,x6,y7,za,B6,C6,D7,Ea,F6,G7,H7,I7,J3,Ka,La,N6,O6,P6,Qa,R6,S6,T6,U6,Va,W6,X6,Z6,!a,#d,$1g,%d,&d,(d,)d g3Ap6,q6,r6,s6,t8,u6,v6,w6,x6,y6,z9,B6,C6,D6,E9,F6,G6,H6,I6,J3,K9,L8,N6,O6,P6,Q8,R6,S6,T6,U6,V8,W6,X6,Z6,!8,#b,$1b,%b,&b,(b,)b g4AA3m,N3m,Y3m g5AA3m,N3m,Y3m g6Ao2h,v8,wg,G29,R29,!29 g7Ao2c,v8,wf,G25,R25,!25 g8AC3w,S3v g9AC3j,S3j gaAt8w,z4r,B4r,D2d,F2d,G17,H17,I2o,J17,L17,M16,O2z,P3k,S4r,T2z,U5c,V17,X17,!3k,#2z,%4r,)2d,*16 gbAt4e,z2c,B2c,D16,F16,Gl,Hl,I1b,Jl,Ll,Ml,O1g,P1r,S2c,T1h,U2n,Vl,Xl,!1r,#1h,%2c,)16,*l gcAt1r,z1r,Ab,Cl,D5,Eb,Fg,Iw,J5,Kb,Lg,R1r,X1r,Zg,!g,#5,%q,&a,)l gdAt16,z16,A7,Ce,D4,E7,Fa,Il,J4,K7,La,R16,X16,Za,!a,#3,%h,&7,)e geDL1f8 gfDo241,A241,M1l2,!1l3 ggDC5h,E27,Fge,Ia87,O1g5,R4q,Uro,Vs,Z4m,%j,(eo,)5qr ghD&3ix giD!2ai gjDz1ei,Da3,I14e gkDsi1,ti2,y2b0,Ii2 glDX4,!20r gmDO136,Xjl gnD!2sk goDO1ye,Z2sj gpDS270 gqDN1ea,O1ea,Y2sj grD$ze gsDDgl,Egl,Pun,$k2 gtDR148,Z148 guDNp5,Qp5,Up5,Wp5,Yp5,%p5,)1e9 gvDR2sj,T50,%2sk,)148 gwDC14e gxDJ118,X13i gyDG1un,Hua,S1xo,Y1xn gzDAk7,Ck7,Hua,I1un,Vn7,Wn8 h0DM2,Pc,!3hj h1DF3iq,O4qx,!2sj h2DP1yd,)1ea h3DO2ai,!2aj h4DO1wj h5DU1ww h6DId,Rgz,!16g h7Dpg0,Bg0,X1c2 h8Dzye,F1lb,!1fp h9DH1k3,U3m,Y3m haDJ1hg,$1vl hbDCk7,F14e,Jq9 hcDB2fw,L2fw,R2nl hdDq194,F91 heDJ18r,)h0 hfDN2dh,U2dg,!1ye,)u6 hgDR1fp,!1fp hhDO1ih,!2ai hiD(14g hjDZ11,#1yx hkDF4cb,O5g7,%5g7 hlD(1ex hmDo1nk,D1nj hnDRu5,Sk4,Wk4,Zk4,!k4,#k4,$a2 hoDZac,#ac,$ac,&kp,)ac hpDJ9l,Y2rj hqDCax,Dlt,G47,Re,#l,%45 hrDD358,H40 hsDB23n,Y20e htDq1ui,Cic huDzmx,E288,Z20e hvDC180 hwDp2fw,t17y,F2fw,P2nl,#2nl hxDR1yd,!1ye hyD!2ai hzDR8y,X8z,!hx i0DRu6,&50 i1Dx169,F16a,O34j i2DI1g6 i3DC180,I1u0 i4DB92,Qon,Z8s i5Dz103,J194 i6Dqye,Zv1 i7DAk7,H1un i8Duf,zf,Ei4,I2hj,J2z,Oe,R29,So,!s,%a0,)52 i9DY1ea iaDQhx,#hx ibDV1nf,)16g icDA1pl,N1ct,)9 idDq1uh ieDSfx,T7y,Zfx,(nv ifDAqd,!so igDO1ea,Rk4,Wu6,%2sj ihDq241,C241,O1l3 iiDZ1if ijDw17y ikDF1sp,U1yj ilDOlz,R147,!g3 imDO1ea inDQso ioDPph,)16g ipD%1c2 iqDN18s,Z18t irD!270 isDP9u,!tj itDPk4,Zk4 iuDq1mf ivDR2bp iwDI2q4,U1,Z4,%2 ixDqfa,!14g,%g6,)g6 iyDwwf izDZ2cw j0DE1jg j1Dq25n j2DDu3,J1o7,Rcg,Win,!22l j3D)1vl j4DG7ap j5D%1km j6DD1eh,Jk7 j7Drccs j8D!ze j9Dq138,ujm,Ajm,Dxc,Xk5,!a3 jaDrvv8,Cvv8,Mvv8,!y6k jbDpvv8,Avv8,Ny6k,!ffk,#bko,%76c jcDq5w,r5w,s5w,t5w,u5w,v5w,w5w,x5w,y2y,C5w,D5w,E5w,F5w,G5w,H5w,I5w,J2y,K5w,L5c,O5u,P5u,Q5u,R5u,S5u,T5u,U5u,V5u,W5u,X2x,!5u,#5u,$5u,%5u,&5u,(5u,)5u jdDwjag,Ojag,!jag,#12kw,%12kw jeDobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk jfDo2et,t2et,w2et,z2et,A2et,D2et,G2et,J2et,O2et,R2et,U2et,X2et,!2et,%2et,)2et jgDyrs,U3uw,X3uw,*rs jhDs2bc,F3uw,R1jk,Srs,U3uw,%334 jiDo1g3,s1g3,v1g3,y1g3,A1g3,D1g3,G1g3,J1g3 jjDobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk jkDq6y,r6y,s6y,t6y,u6y,v6y,w6y,x6y,y3h,z23,C6y,D6y,E6y,F6y,G6y,H6y,I6y,J3h,K6y,O6y,P6y,Q6y,R6y,S6y,T6y,U6y,V6y,W3h,!6y,#6y,$go,%go,&go,(go,)go jlDFrs,Irs,Vdw,$1xg,%rs,)yq jmDo1hxo,ydw,Avv8,Cvv8,Irs,M1u1s,Yy6k jnDR1jk joDN1xg,O1xg,Y3uw jpDYhd,!hd,$hd,%hd,&hd,(hd,)hd jqDq15o,srs,D3uw,N1xg,Pdw,Rrs,#1xg jrDprs,A1jk,N1jk,Y1xg jsDobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk jtDNyq,Qyq,Uyq,Wyq,Yyq,%yq,)1xg juDR3uw,%3uw,)1jk jvDG3uw,R1xg,)3uw,*rs jwDqyq,%dw jxDz3uw,R3uw,X3uw jyDxrs,Drs,Ers,Irs,Srs,V15o,Xdw,Y3uw,%rs jzDrrs,Drs,Srs,Vdw k0DDrs k1Dprs,Brs,Frs,Ors,!rs k2DF3uw,O6k4,!3uw k3Dp6y,q6y,r6y,s6y,t6y,u6y,v6y,w6y,x6y,y3h,z3h,B3h,Caf,D6y,E6y,Fdw,Gdw,Hdw,Idw,J6y,K6y,Oyq,Syq,Y1xg k4DI1xg,O2w6,R2w6,Ybko k5Dyrs k6DRrs,Zrs k7Dq1xg,w1xg,C3uw,M1xg,Q1xg,S3we,Y3uw,!3uw k8DBrs,Mrs,!rs k9Dp3uw,A3uw,N3uw,Y3uw kaDzrs,Grs,Hdw,J104 kbDobko,Abko,Mbko,Ybko kcDC28k,R3uw,#1xg kdDq2mg keDsrs,Frs,Srs,%rs kfDo2te,p2te,q2te,r2te,s2te,t2te,u2te,v2te,w2te,x2te,y2te,z5ms,A2te,B2te,C2te,D2te,E2te,F2te,G2te,H2te,I2te,J2te,K2te,L5ms,P3sq,Q3sq,R3sq,S3sq,T3sq,U3sq,V3sq,W3sq,X3sq,Y2uk,Z2uk,!2uk,#2uk,$2uk,%2uk,&2uk,(2uk,)2uk kgDx2bc,B7ps,Dffk,H99c,Vrs,(bko khDCrs,#rs kiDN69,O69,P69,Q69,R69,S69,T69,U69,V69,W69,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk kjDpdw,qdw,rdw,sdw,tdw,udw,vdw,wdw,xdw,ydw,Bdw,Cdw,Ddw,Edw,Fdw,Gdw,Hdw,Idw,Jdw,Kdw,Ndw,Odw,Pdw,Qdw,Rdw,Sdw,Tdw,Udw,Vdw,Wdw,Zdw,!dw,#dw,$dw,%dw,&dw,(dw,)dw kkDs69,t69,u69,v69,w69,x69,y69,z69,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk klDyrs,Vdw,!rs,)rs kmDp1lv,t37q,u1t3,v1t3,w1t3,x1t3,y1t3,z1t3,Awj,Bsy,D1lw,Esy,Fsy,Gsy,Hsy,Isy,Jsy,Ksy,Lsy,Msy,W31y,$3uw,)k knDsrs,xrs,Frs,Idw,O3uw,Pdw,Rrs,Srs,U1xg,Vdw,Z7ps,%1jk,)6y,*rs koDsrs,C3uw,R1jk,S2bc,U1jk,V1jk,Z3uw,%334 kpDqrs,srs,yrs,Drs,Frs,O1jk,Rrs,!rs,%rs,)rs kqDs7ps,trs,vrs krDt1xg,Cyq,I1xg,Jyq,N1xg,R1xg,Y1xg ksDp3uw,B3uw,M3uw ktDo1xg,P3uw,Y3uw,(dw kuDN2w6,Q2w6,T2w6,W2w6,Zbko kvDryq,tyq,wyq,zyq,H3uw,R3zh,%3uw kwDF12kw,R7ps,X12kw kxDq12kw,u3uw,v3uw kyD)2bc kzDR15o,Srs,Wrs,Zrs,!rs,#rs,$dw l0Do1g3,t1g3,w1g3,z1g3,A1g3,D1g3,G1g3,J1g3,M1g3,P1g3,S1g3,V1g3,Y1g3,#1g3 l1DC15o,Idw,N1jk,Vrs,Y1xg l2DOrs l3Dx3uw,F3uw,Irs,O3uw,!3uw l4Dq3uw,B3uw,Y3uw l5D!dw l6Do3uw,A3uw,M3uw,Y3uw l7DG7ps,J7ps l8Dx15o,A3uw,M3uw,Y3uw l9Do1g3,t1g3,w1g3,z1g3,A2et,D4c9,G2et,J2et,M2w6,P2w6,V2w6,Y2w6,%2et,)2et laDE2s,Rdw lbDxdw,Idw lcDo1g3,t1g3,w1g3,z1g3,B2et,E2et,H2et,K2et,M2et,P2et,S2et,V2et,Y2et,#2et,&2et ldDo15o,A15o,M3h,N3h,O3h,P3h,Q3h,R3h,S3h,T3h,U3h,V3h,W3h,X3h,Y3h,Z3h,!3h,#3h,$3h,%3h,&3h,(3h,)3h leDqrs,srs,C1xg,O1xg,Urs,Z1xg lfDQdw,$dw lgDo2b,p2b,q2b,r2b,s2b,t2b,u2b,v2b,w2b,x2b,y2b,z2b,A4m,B2b,C2b,D2b,E2b,F2b,G2b,H2b,I2b,J2b,K2b,L2b,S2b,T2b,U2b,V2b,W2b,X2b,Y3h,Z3h,!f2,#bl,$bl,%bl,&bl,(bl,)bl lhDByq,E1w7,Hyq,Kyq,M1g3,P1g3,S1g3 liDRdw,Xdw,!rs ljDydw,E1ab,V1ab lkDo5sc llDDrs lmDo2k6,p2k6,q2k6,r2k6,s3by,t2k6,u2k6,v2k6,w2k6,x2k6,y2k6,z2k6,A2k6,B2k6,C2k6,D2k6,E2k6,F2k6,G3lr,H3lr,I3lr,J3lr,K3lr,L3lr,P3sq,Q3sq,R3sq,S3sq,T3sq,U3sq,V3sq,W3sq,X3sq,Y2uk,Z2uk,!2uk,#2uk,$2uk,%2uk,&2uk,(31i,)2uk lnD#dw loDoyq,tyq,wyq,zyq,Ayq,Dyq,Gyq,Jyq,M5sc,P5sc,R1xg,Z5eg,%48s lpDyrs,Ars,Mrs,Uku lqDt15o lrDzvv8,Xxy8,Yy6k lsDr1xg,s1xg,u1xg,x1xg ltD%rs luDq7ps,C7vh,O7ps,Vdw,!7ps lvDsame,vame,yame,A7yt,Dfxm,G7yt,J7yt,M7yt,P7yt,S7yt,V7yt,Y7yt,#7yt,&7yt lwDobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk lxDY1xg lyDQrs,#rs lzDzrs m0DE15o,Myq,Pyq,Syq,V1xg,Yyq,#yq,&yq m1Do1g3,s1g3,v1g3,y1g3,A1g3,Byq,D2et,G2et,J2et,M2et,S2et,V2et,Y2et,#2et,&2et m2DUdw,*1jk m3DQdw m4Dyrs m5Dq1xg,yrs,B1xg,O1xg,V6y,Z3uw m6Dtrs,B1xg,Frs,Jrs,N3uw,V19u,Y3uw m7DC4h4,O4mo,!3uw m8DG3uw m9Dpyq,syq,vyq,yyq,Byq,Eyq,Hyq,Kyq,Myq,Pyq,Syq,Vyq,Yyq,#yq maDO1xg,Rrs,W15o,%3uw mbDq7ps,C7ps,Ow0s,!1vqw mcDZbko mdDo3uw,M3uw,Z2et meDq6y,Cdw,!dw mfDB3uw,I4mo mgDFrs,Irs mhDVrs,#rs miDr1xg,F1xg,R2bc,Udw,Vdw,$dw mjDIrs mkDo8c,p8c,q8c,r8c,s8c,t8c,u8c,v8c,w8c,xgo,y8c,z8c,A8c,B8c,C8c,D8c,E8c,F8c,G8c,H8c,I8c,J8c,K8c mlDy1g3,A2et,D2et,G2et,J2et,M2et,P2et,S2et,V2et mmDoyq,tyq,wyq,zyq mnDVrs,)3uw moDobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk mpDOyq,Ryq,Uyq,Xyq,!yq,%yq,)yq mqDM1tz,P1tz,Syq,Vyq,Yyq,#yq,&yq,*yq";
const DT1 = "mrDY1xg msDBdw,Ndw,Zdw mtDoyq,tyq,wyq,Ayq,Dyq,Gyq,Jyq,M3uw,S3uw,X2et,!2et,%2et,)2et muDps5w,C3uw,!rs mvDN1xg,Z1xg mwDobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk,$bk,%bk,&bk,(bk,)bk mxDQdw,Y3uw myDo7ps,s7ps,v8pw,y6y,A3uw,Dbko,Hbko,I438,Obko,Rbko,Ub18,Z3uw,!7ps,%3uw,&3uw,(7ps,)76c mzDYrs n0DArs n1Dqrs,ydw,Brs,Vdw n2DFrs,Rrs n3DU3uw n4Do2et,s2et,v2et,y2et,A2et,E2et,G2et,J2et,M2w6,P2w6,S2w6,V2w6,Y2w6,#2w6 n5Do3uw,A3uw n6D!bko n7DK1xg,L1xg n8Dobk,pbk,qbk,rbk,sbk,tbk,ubk,vbk,wbk,xbk,ybk,zbk,Abk,Bbk,Cbk,Dbk,Ebk,Fbk,Gbk,Hbk,Ibk,Jbk,Kbk,Lbk,Mbk,Nbk,Obk,Pbk,Qbk,Rbk,Sbk,Tbk,Ubk,Vbk,Wbk,Xbk,Ybk,Zbk,!bk,#bk n9Du3uw,yyq,Fyq,H3uw,M8ql,P7yt,S7yt,V7yt,Y8ql,#7yt,&7yt naDrrs,x2s,N2bc,Zbko,!1jk nbDo71h,s7yt,w7yt,yku,z7yt,A2et,D2et,Fku,G2et,J2et,Mdw,N4tm,Q4tm,T4tm,W4tm,Ydw,Z4tm,$4tm,(4tm ncDu1xg ndDY1xg neDAyq,Dyq,Gyq,Jyq,O1yl,R1yl,Uzv,Xzv,!zv,&zv,)zv nfDp5sc,B5sc,O2et,U9n8 ngDB6y,C6y,D6y,E6y,Fdw,Gdw,Hdw,Idw,J6y,K6y,O6y,P6y,Q6y,R6y,S6y,T6y,U6y,V6y,W6y,X6y,Y1xg nhDMrs,Rrs,V104,!15o,%rs niDZjag njDo37,p6e,q6e,r6e,s6e,t9l,u6e,v6e,w6e,x6e,y6e,z9l,A37,B6e,C6e,D6e,E9l,F6e,G6e,H6e,I6e,J6e,K9l,L6e,M37,N6e,O6e,P6e,Qbb,R9u,S9u,T9u,U9u,V4x nkDu1xg nlD&dw nmDZ15o nnDO7ps,Y7ps noD)rs npD$uk nqDQrs nrDVdw nsDq2b,r2b,s2b,t2b,u2b,v2b,w4m,x2b,z2b,C2b,D2b,E2b,F2b,G2b,H2b,I4m,J2b,L2b,O2b,P2b,Q2b,R2b,S2b,T2b,U98,!2b,#2b,$2b,%2b,&2b,(2b ntDQyq0 nuDW8o,X8o,Y1xg nvDYr08,Z3uw,!rs,$ffk,%cvw nwDyrs,Irs,Jrs nxDIrs,)dw nyDtrs,Jrs nzD)dw o0Dq1xg,t1xg,y1xg,F1xg,O7ps o1Dq1xg,t1xg,y1xg,F1xg,O3uw,U3uw o2Dq1xg,t1xg,y1xg,I1xg,R7ps o3Dy1jk,Frs,I334,X1xg,)3uw o4DAbko,O3uw o5Dq1xg,y1xg,F3uw,W7ps o6Dq1xg,y1xg,F3uw,O3uw o7Dq1xg,y1xg,F3uw,O3uw o8DT1bu8 o9DT1bu8 oaDT1bu8 obDT1bu8 ocDR1bu8 odD)1bu8 oeD(1bu8 ofDI18lk ogDA7ps,C16,Fbx,Iab,J3jk,Paq,R25,Saq,%24k ohDz2j,C3td,E2g,Fay,Iab,J2r7,Paq,Saq,Z30j oiDs1n,t5k,wep,z2j,C2l9,Fay,Iab,J2vs,$3md ojDx46,z1j,Cco,F43h,Ihc,J28h,Paq,R3j,S5h,%1ug okDt3uw,F3uw,O3uw,)3uw olDt3uw,H3uw,O3uw,)3uw omDt3uw,F3uw,O3uw,)3uw onDt3uw,F3uw,O3uw,)3uw ooDPk1g8,Qp2s,Rp2s opDxrs,z1jk,I3uw,U15o,&1xg,(1xg oqDr3uw,y1jk,Q1xg,Z3uw orDsrs,u1jk,I1xg,R3uw,$2bc osDydw,G3uw,R2bc,$3uw otDt3uw,F3uw,Q3uw,)3uw ouDr3uw,Eku,H334,P20x,!3uw ovDF3uw,Q3uw,!3uw owDt1xg,B1jk,Cku,R1xg,!4fq oxDt334,C3uw,O1xg,R1xg,%3uw oyDsrs,wrs,y2bc,I1xg,Q3uw,%3uw ozDF2bc,Irs,U3uw,!3uw p0Dr1xg,D3uw,S3uw,%15o p1Ds3lr,F2qj,N3mb,&6y p2Dx3ig,F2vd p3DW3oz p4DN3of p8Hobbb0,u819x,Ab09c,G8umo p9Ho3f60,u5mpg,A69y6,G2xxi,S8m86,Y841o paHu1q5c,A4744,Gof56,M2uic pbHGl96,M25zo,S1g26,Y1leo,&1ari pcHo15r6,A1kuy,G3ws6 pdHY11ji peHS1c84 pfHMpgo piQo6b9,r6b9,u6b9,x6b9,A6b9,D6b9,G6b9,J6y0,M6y0,P7pu,S5sc,V4r0,Y4r0,#4qy,&4qx pjQo78r,rcmc,u619,xb7i,A4j0,D4iz,G4ix,J4ix,M4ix,P3hi,S2gx,V2tl,Y2mu,#2mu,&2mu pkQoe49,re49,ual9,xal9,Aal9,Dal9,Gal9,Jal9,Mal8,Pal6,Sal6,Val6,Yal6,#al6,&al6 plQr9x6,u9x6,xbko,Abko,Dbko,Gbko,Jbko,Mbko,P9x6,S9x6,V9x4,Y9x3,#8oi,&8oi pmQojai,rjai,ucv0,xjaf,Ajaf,Djaf,Gjaf,Jjaf,Mjaf,Pcv0,Scv0,Vjaf,Yjaf,#jaf,&12kx pnQojaf,rjaf,ucv0,xcv0,Acv0,D9n9,Gcv0,Jjaf,Mcv0,Pcuz,Scux,Vcux,Y9n9,#7pr,&cux poQouv6,ruv3,uuv3,xuv3,Auv3,Duv3,Guv3,Juv3,Muv3,Pffl,Sffl,Vffl,Yffl,#ffl,&ffl ppQouv5,rkkr,ukkr,xkkr,Akkr,Dkkr,Gkkr,Jkkr,Msai,Psai,Ssai,Vsai,Ysai,#sai,&l7x pqQo6n9,r6n6,u6n6,x7dr,A5jc,D6bu,G6bu,J7dr,Migi,Pigi,Sigi,V10wx,Yigi,#7dr prQo20ao,r4kx,u3yx,x493,A4kx,D4yl,G4yl,Jatp,M5yc,P5eu,S5eu,V5yc,Y5yc,#5yc,&7fx psQollu,rllr,ullr,xllr,An5c,Dllr,Gsxo,Jsxo,M12kx,P12kx,S12kx,Vsxo,Yuv3,#155i,&uv3 ptQoe39,r5vc,u5vc,x5vc,Ahm3,Dhm3,Ghm3,Jhm3,Mhm3,Phm3,Shm0,V71l puQodi3,r903,uasx,xasx,Aasx,Dasx,Gasx,Jasw,M7pr,P7pr,S7pr,V7pr pvQojai,rjai,ujai,xjag,Ajaf,Djaf,Gjaf,Jjaf,Mjaf,Pjaf,Sjaf,Vjaf,Yjaf,#cv0,&cv0 pwQo5sc,r5sc,u5sc,x5sc,A9n9,D9n9,G9n9,J9n9,M9n9,P7ps,S7pr,V7pr,Y7pr,#7pr,&7pr pxQo9n9,r9n9,u9n9,x9n9,A9n9,D9n7,G9n6,J9n6,Mbko,Pbko,Sbko,Vbko,Ybko,#bko,&bko pyQo95c,r95c,u95c,x95c,A95a,D959,G959,J959,M7mf,P7mf,S7mf,V7mf,Y19r pzQA7ax,D8rk,G69f,J7ax,M8ri,P7ax,S7ax,V69f,Y5h9,#3ni q0Qo6y0,r6y0,u6y0,x7pu,A5sc,D6m3,G6m3,J7pr q1Qobko,rn5c,ukkr,xkkr,Abko,Dffl,Gffl,Jffl,Mn5c,Pbko,Sffk,Vffi,Yffi,#bko q2Qojaf,rjaf,ucv0,xcv0,Acv0,D9n9,Gcv0,Jjaf,Mcv0,Pcux,Scux,Vcux,Y9n9,#7pr q3Qo6ux,r6ux,u6ux,x6ux,A6ux,D7pu,G7pu,J7pu,M7pr,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr q4Qo5sc,r6m6,u6m6,x6m3,A6m3,D6m3,G6m3,J6m3,M6m3,P6m3,S6m3,V6m3,Y6m3,#6m3,&6m3 q5Qollu,rllr,ullr,xllr,An5c,Dllr,Gsxo,Jsxo,M12kx,P12kx,S12kx,Vsxo,Yuv3,#155i,&uv3 q6Qoaac,rffl,uaac,xaac,Affl,Dffl,Gffl,Jffl,Mffl,Pffl,Sffl,Vffj,Y7pr,#7pr,&aac q7Qo7pu,r5if,u5if,x5if,A4to,D4tl,G4tl,J4tl,M4tl,P4tl,S5if,V5if,Y5if,#5if,&5if q8Qobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x q9Qoeox,reox,ueox,xeox,Aeox,Deox,Geov,Jeou,M8tc,P8tc,S8tc,Vhmo,Y7cf,#7cf,&7cf qaQobko,rbko,ubko,xbko,Abko,Dbko,Gbko,Jbko,Mbko,Pbko,Sbko,Vbko,Ybko,#99c,&99c qbQobko,rbko,ubko,x7pu,A7pu,D7ps,G7pr,J7pr,M7pr,P7pr qcQobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x qdQr1pr,u3fi,x333,A333,D333,G2t0,J2t0,M2t0,P2t0,S2t0,V2oo,Y2oo,#2om,&2kl qeQohd0,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mkkr,Pkkr,Skkr,Vkkr,Ykkr,#kkr,&ffi qfQohd0,rhd0,uhd0,xhd0,Ahd0,Dn5c,Gn5c,Jhd0,Mhd0,Pdw0,Sdw0,Vdw0,Ydw0,#dw0,&dw0 qgQo6m3,r99c,u7pu,x6m3,A903,D7pr,G8oi,J8oi,M8oi,P8oi,Sbko,V9x6,Y8oi,#8oi,&7pr qhQo22yf,r4qz,u446,x4er,A4qx,D556,G556 qiQoaaf,raad,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,Maac,P8ti,S8ti,V8ti,#6fi,&6fi qjQo79x,r79x,u79x,x79x,Adic,D68i,G68i,J68i,M573,P573,Sae3,V573,Y79x,#79x,&79x qkQo9n9,r9n9,u9n9,x9n9,A9n9,D9n9,G9n9,J9n9,Mcux,Pcux,Scux,V7pr,Y7pr,#7pr,&9n8 qlQo9n9,r9n9,u9n9,x9n9,A9n9,Gcuz,Jcux,Mcux,Pcux,Scux,V9n9 qmQoeox,reox,ueox,xeox,Aeox,Deox,Geov,Jeou,M8tc,P8tc,S8tc,Vhmo,Y7cf,#7cf,&7cf qnQobko,rbko,ubko,xbko,Abko,Dbko,Gbko,Jbko,Mbko,Pbko,Sbko,Vbko,Ybko,#99c,&99c qoQo8n9,r4bo,u4bo,x4bn,A8n9,D7xc,G7xc,J7xc,M4r6,P4r6,S4r6,V5a9,Y5a9,#5a9,&5a9 qpQo4mo,r4mo,u4mo,x4mo,A4mo,D47i,G47i,J47i,M4mo,P4mo,S4mo,V559,Y557,#556,&556 qqQo5sc,r5sc,u5sc,x7ps qrQS557 qsQrccf,u99c,x99c,A7pu,D7pr,G99c,J99c,M99c,P99c,S99c,V99c,Y99c,#99c,&99c qtQD9xu,Ge79,P844,S423,V52l,Y9gu quQo6ux,r6ux,u6ux,x6ux,A6ux,D7pu,G7pu,J7pu,M7pr,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr qvQo5sc,r6m6,u6m6,x6m3,A6m3,D6m3,G6m3,J6m3,M6m3,P6m3,S6m3,V6m3,Y6m3,#6m3,&6m3 qwQoffl,rffl,uffk,xkkr,Akkr,Duv3,Guv3,Juv3,Mn5c,Pn5c,Sn5c,Vn5c,Yn5c,#n5c,&n5c qxQon5c,rffl,uffl,xffl,Affl,Dffl,Gffl,Jffl,Mffi,Pffi,Sn5c,Vn5c,Yjaf,#jaf,&jaf qyQo6xc,r6xc,u6xc,x6xc,A5xo,D5xo,G5xo,J5xo,M570,P4m9,S4m8,V98f,Y4m6,#570,&570 qzQo5if,r5if,u5if,x5if,A4to,D4to,G4tm,J4tl,M4tl,P4tl,S4tl,V5if,Y5if,#5if,&4tl r0Qojs6,rjs6,ujs6,D4y1,Gaic,J5kc,M7f3,P8h9,S8h9,V9w3,Y9w3,#9w3,&9w3 r1Qo893,r893,u893,x55o,A55o,Dc19,Geqi,J7ux,M7ux,P7ux,S7ux,V963,Yb03,#b03,&b03 r2Qo6ux,r6ux,u6ux,x6ux,A6ux,D7pu,G7pu,J7pu,M7pr,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr r3Qo5sc,r6m6,u6m6,x6m3,A6m3,D6m3,G6m3,J6m3,M6m3,P6m3,S6m3,V6m3,Y6m3,#6m3,&6m3 r4Qoffl,rffl,uffl,xffl,Affl,Dffl,Gffk,Jffi,Mffi,Pbko,Sbko,Vbko,Ybko,#bko,&ffi r5Qucux,xcux,Affl,Dffl,Gffl,Jffl,Mffl,Pbko,Sbko,Vbko,Ybko,#bko,&ffi r6Qo20ao,r4kx,u3yx,x493,A4kx,D4yl,G4yl,Jatp,M5yc,P5eu,S5eu,V5yc,Y5yc,#5yc,&7fx r7QS7pt,Vbko,Ybko,#99c,&7pr r8Qogsu,rgsu,udfx,xdfx,Adfx,Ddfx,Gdfx,Jdfx,Mdfu,Pdfu,Sdfu,Vdfu,Ydfu,#dfu,&dfu r9Qo6f9,r6f9,u6i6,x4tf,A4tf,D4tf,G5s6,Jbk9,M89c,P786,S786,V599,Y3m3,#3m3,&4tf raQo8ku,rlg0,uaq0,xaq0,A8ku,D8ku,G8ku,J8ku,M8ku,P8ku,S8ku,V8ku,Y8ku,#8ku,&8ku rbQo6sr,rgbf,u85r,x85r,A85r,D85r,G85r,J85r,M85r,P85r,S85r,V85r,Ygbf,#85p,&85o rcQo64c,reor,u7cd,x7cc rdQo53l,rc8l,u64c,x64b reQo6y0,r6y0,u556,x556,A6ux,D669,G4mo,J4mo,M556,P556,S556,Vcci,Ycci,#ccf,&ccf rfQo8n9,r4bo,u4bo,x4bn,A8n9,D7xc,G7xc,J7xc,M4r6,P4r6,S4r6,V5a9,Y5a9,#5a9,&5a9 rgQohd0,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mkkr,Pkkr,Skkr,Vkkr,Ykkr,#kkr,&ffi rhQohmy,rhmx,uhmx,xhmx,Ahmx,Dhmx,Ghmx riQoffl,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mffl,Pffl,Sffl,Vffl,Yffj,#ffi,&ffi rjQobko,r9x6,u9x6,xbko,Abko,Dbko,Gbko,Jbko,Mbko,P9x6,S9x6,V9x4,Y9x3,#8oi,&8oi rkQP5m0,S5m0,V669,Y669,#667 rlQo8ti,r7pr,u7pr,x7pr,A7pr,D7pr,G7pr,J8ti,M8ti,P8ti,Saaf,Vaaf,Yaad,#aac,&aac rmQu6y0,x6y0,A7pu,D7pt,G9x6,J7pr,M4qx,P5m0,S669,V7pr,Y4tl rnQD7ps,G8oi,J8oi,M8oi,P8oi,Sbko,V9x6,Y8oi,#8oi,&7pr roQD6m3,G6m3,J7pt rpQobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x rqQr1pr,u3fi,x333,A333,D333,G2t0,J2t0,M2t0,P2t0,S2t0,V2oo,Y2oo,#2om,&2kl rrQo9u6,r9u6,u9u6,x9u6,Abko,Dbko,Gbko,Jbko,Masx,Pasx,Sasx,Vasx,Yasu,#aac,&7pr rsQo3l3,rar9,uar9,xar9,Aar9,Dar9,Gar9,Jar9,Mw9s,P766,S766,V766,Y766,#766,&5do rtQr99c,x99c,Abko,Dffk,Gbko,Sn5c,Ybko,&bko ruQrccf,uccf,xffl,Skkr,Yffl,&ffk rvQoppx,rppx,uppx,xppx,Auv6,Duv6,Guv6,Juv3,Muv3,Puv3,Suv3,Vppx,Yppx,#ppx,&n5c rwQohd0,rhd0,uhd0,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mn5c,Pn5c,Sn5c,Vn5c rxQolsr,rlsr,ugci,xlsr,Alsr,Dlso,Glso,Jlso,Mlso,Plso,Sd2u,Vlso,Ygci,#gci ryQoffl,rffl,uffl,xffl,Affl,Dffl,Gffi,Jffi,Mffi,Pkkr,Skkr,Vkkr,Ykkr,#uv3 rzQx7pr,Accf,Dccf,Gaad,Jaac,Maac,Paac,S8ti,V8ti,Y8ti,#8ti,&8ti s0Qo7pu,r5if,u5if,x5if,A4to,D4tl,G4tl,J4tl,M4tl,P4tl,S5if,V5if,Y5if,#5if,&5if s1Qo8ku,rlg0,uaq0,xaq0,A8ku,D8ku,G8ku,J8ku,M8ku,P8ku,S8ku,V8ku,Y8ku,#8ku,&8ku s2Qo6sr,rgbf,u85r,x85r,A85r,D85r,G85r,J85r,M85r,P85r,S85r,V85r,Ygbf,#85p,&85o s3Qun5c,xn5c s4Qo6b9,r6b9,u6b9,x6b9,A6b9,D6b9,G6b9,J6y0,M6y0,P7pu,S5sc,V4r0,Y4r0,#4qy,&4qx s5Qo7pu,r6m3,u7pu,x7pu,A7ps,D7pr,G7pr,J7pr,M7pr,P6m3,S6m3,V6m3 s6Qrkkr,uffl,xffl,Affj,Dffi,Gffi,Jffi,Mjaf,Pl7x,Sl7x,Vl7x,Yl7x,#l7x,&l7x s7Qoffl,rffl,uffl,xffl,Affl,Dffk,Gffi,Jffi,Mbko,Pbko,Sbko,V99c,Y99c,#6m3,&6m3 s8Qo12kx,rjaf,ujaf,xjaf,Acv0,Dcv0,Gcv0,Jcv0,Mcux,Pcux,S9n9,V9n9,Y9n9,#cux,&cux s9Qobko,rbko,ubko,xffl,Ajah,Djaf,Gjaf,Jjaf,Mjaf,Pjaf,S9n9,V9n9,Y7pr,#cv0,&9n9 saQo4mo,r3ux,u47i,x47i,A47i,D47i,Gbko,Jbko,Mbko,Pbko,Sbko,Vbko,Yffl,#ffl,&ffj sbQJ9n9,Mbko,Psxo,Skkr,Vkkr,Ykkr,#9n8,&9n6 scQoffl,rffl,uffl,xffl,Affi,Di06,Gi06,Ji06,Mffi,Paac,S9x6,V9x6,Ydw0,#ccf,&ccf sdQA9cf,D9cf,Gaii,J70c,Moj3,P8er,S70c,V70c,Yaii,#aii,&aih seQoaaf,raaf,u7pr,x7pr,A7pr,D7pr,G8ti,Jaae,Mccf,Pccf,Sccf,Vaac,Y8ti,#8ti,&bko sfQo6ux,r6ux,u6ux,x6ux,A6ux,D7pu,G7pu,J7pu,M7pr,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr sgQA7pu,D6m3,G6m3,J6m3,M6m3,P7pu,S7ps,V99c,Y99c,#7pr,&7pr shQG6fi,J6fi,M6fh,P5if,S5if,V5if,Y5if,#4tl,&4tl siQG59f,J59f,M3i9,P3i9,S3uw,V3ou,Y3ou,#3ou,&3jc sjQG35o,J35o,M35o,P35o,S35m,V30o,Y30o,#30o,&2w6 skQuaac,xcv0,Acv0,Dcv0,Gcuz,Jcux,Mcux,P9n9,S7pr slQA1xf,D5sc,G3ux smQMuv6,Puv6,Suv4,Vuv3,Yuv3,#uv3,&uv3 snQo6fi,r8ti,uju9,x7pr,A8th,D6m3,G6m3,J7pr,M4mo,P556,S3ux,V3ux,Y3ux,#2kl,&5sc soQo6y0,r6y0,u5sc,x5sc,A5sc,D5sc,G7pr,J8oi,M9x6,P9x6,S8oi,V9x6,Y9x6,#9x5,&9x3 spQo22yf,r4qx,u446,x4eq sqQM7ps,Pn5c,Sn5c,Vn5c,Yn5c,#n5c,&n5c srQP8ti,S8tf,V8tf,#6fi,&6fi ssQoffl,rffl,ucv0,x7pr,Ajai,Djag,Gjaf,Jjaf,Mjaf,Pr09,Sn5c,Vn5c,Yjaf,#jaf,&n5c stQxaac,Affl,D12kx,J12kx,Mcuz,Pjaf,Sjaf,V12kx,Yjaf,#12kx,&jaf suQM7ps,Pn5c,Sn5c,Vn5c,Yn5c,#n5c,&n5c svQoaaf,raaf,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,Maad,P8ti,S8ti,V8ti,Y7pr swQrjai,ujai,xjai,Ajai,Djah,Gjaf,Jjaf,Mjaf,Pjaf,Sjaf,Vjaf,Yjaf,#jaf,&jaf sxQoffl,rffl,uffl,xffl,Affl,Dffl,Gffk,Jn5c,Mn5c,Pffi,Sffi,Vffi,Yn5c,#bko,&bko syQo9n9,r9n9,u9n9,x9n9,A9n9,D9n7,G9n6,J9n6,Mbko,Pbko,Sbko,Vbko,Ybko,#bko,&bko szQo95c,r95c,u95c,x95c,A95a,D959,G959,J959,M7mf,P7mf,S7mf,V7mf,Y19r t0Qo7pu,r7pu,u7pt,x7pr,A7pr,D7pr,G7pr,J7pr,M8ti,P7pr,Sn5c,Vn5c,Ybko,#bko,&bko t1Qo5sc,r5sc,u5sc,x5sc,A5sc,D5sc,G5sc,J5sc,M6m3,P5sc,Sn5c,Vn5c,Ybko,#bko,&bko t2Qo2qi,r2bc,u2i9,x2i9,A3cf,D3cf,G3i9,J7pr,M99c,P99c,S99c,V99c,Yffl,#ccg,&ccf t3Qo2t0,r3k9,u3ux,x3ux,A47i,D5sc,G6m3,J6m3,M6m3,P6m3,S8ti,V8ti,Yaac,#aac,&aac t4Qoe49,re49,ual9,xal9,Aal9,Dal9,Gal9,Jal9,Mal8,Pal6,Sal6,Val6,Yal6,#al6,&al6 t5Qobko,rbko,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c t6QDb53,Gb53,Jb53,Mb53,Pb53,S8cu,V8cu,Ydxd,#dxc,&dxc t7Qo7pu,r6m3,u7pu,x7pu,A7pt,D7pr,G7pr,J7pr,M7pr,P6m3,S6m3,V6m3,Y6m3,#6m3,&6m3 t8Qo6m3,r5sc,u5sc,x559,A559,D557,G556,J556,M556,P556,S556,V556,Y4mo,#4mo,&47i t9Qo9ju,r9ju,u2v6,Mukf,P19ul,S1wrx,V1wrx,Yfa6,#mxc,&mxa taQojai,rjag,ujaf,xjaf tbQo5sc,r5sc,u5sc,x5sc,A9n9,D9n9,G9n9,J9n9,M9n9,P7ps,S7pr,V7pr,Y7pr,#7pr,&7pr tcQS668,V99c,Y99c,#99c,&99c tdQon5c,rbko,ubko,xbko,Abko,Dbko,Gn5c,Jn5c,M12kx,Pjai,Sjah,Vjaf,Yjaf,#jaf,&jaf teQo6fi,r6fi,u6fi,x6fi,A7pr,D7pr,Gffk,Jffi,M99c,Pasx,S99c,V99c,Y99c,#99c,&99c tfQo8ku,rlg0,uaq0,xaq0,A8ku,D8ku,G8ku,J8ku,M8ku,P8ku,S8ku,V8ku,Y8ku,#8ku,&8ku tgQo6sr,rgbf,u85r,x85r,A85r,D85r,G85r,J85r,M85r,P85r,S85r,V85r,Ygbf,#85p,&85o thQohv0,rhv0,ubwo,xbwo,A4rh tiQraad,uaac,xaaf tjQo1063,r1063,u1063,x1063,A1063,D20c6,J1063,M1063,P1063,S17ei,V17ei,Y17ei,#17ei,&17ei tkQoi8c,ri8a,ui89,x10gl,A10gl,D10gl,G10gl,J10gl,P3n9,Sel0,Vi89,Ylvl,#lvl,&el0 tlQo99c,r99c,u99c,x99c,A99c,D99c,G99c,J99c,M99c,P7pu,S7pu,V7pr,Y7pr,#7pr,&7pr tmQoaaf,raae,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,Maac,P8ti,S8ti,V8ti,Y7pr,#6fi,&6fi tnQoffl,rffl,uffl,xffl,Affi,Di06,Gi06,Ji06,Mffi,Paac,S9x6,V9x6,Ydw0,#ccf,&ccf toQAaaf,Daac tpQobko,rbko,ubko,xbko,Abko,Dbko,G7ps,Jbko,M99c,P99c,Sbko,Vbko,Ybko,#bko,&bko tqQo9n9,r9n9,u9n9,x9n9,G7pr,Jcv0,Mcv0,Pcv0,Scuy,Vcux,Ycux,#cux,&cux trQoaaf,raae,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,Maac,P8ti,S8ti,V8ti,Y7pr,#6fi,&6fi tsQo6fi,r5if,u5if,x5if,A5if,D6fi,G6fi,J6fi,M7pr,P7pr,S7pr,V7pr,Y6fi,#6fh,&5if ttQo6y0,r6y0,u556,x556,A6ux,D669,G4mo,J4mo,M556,P556,S556,Vcci,Ycci,#ccf,&ccf tuQo4mo,r4mo,u4mo,x4mo,A3ux,D3i9,G47i,J47i,M4mo,P4mo,S4mo,Vcci,Ycch,#ccf,&ccf tvQPuv6,Suv5,Vuv3,Yuv3,#uv3,&bko twQo7pu,r5if,u5if,x5if,A4to,D4tl,G4tl,J4tl,M4tl,P4tl,S5if,V5if,Y5if,#5if,&5if txQobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x tyQoe39,r5vc,u5vc,x5vc,Ahm3,Dhm3,Ghm3,Jhm3,Mhm3,Phm3,Shm0,V71l tzQodi3,r903,uasx,xasx,Aasx,Dasx,Gasx,Jasw,M7pr,P7pr,S7pr,V7pr u0Qo20ao,r4kx,u3yx,x493,A4kx,D4yl,G4yl,Jatp,M5yc,P5eu,S5eu,V5yc,Y5yc,#5yc,&7fx u1Qo6y0,r6y0,u5sc,x5sc,A5sc,D5sc,G7pr,J8oi,M9x6,P9x6,S8oi,V9x6,Y9x6,#9x5,&9x3 u2QMdw0,Pdw0,Sdw0,Vdw0,Ydw0,#dw0,&dw0 u3QMccf,P8ti,Saaf,Vaaf,Yaac,#aac,&aac u4Qo4tl,r4tl,u4tl,x6fi,A6fi,D6fi,G6fi,J6fi,M6fi,P6fi,S6fi,V6fi,Y7pr,#7pr,&7pr u5Qo5sc,r5sc,u5sc u6QMn5c,Pyq0,Syq0,Vyq0,Yyq0,#yq0,&yq0 u7Qoccf,rccf,uccf,xccf,Affl,Dccf,Gccf,Jffl,Mffl,Pffl,Sffl,Vffl,Yaaf,#aad,&ccf u8Qo6fi,r6fi,u6fi,x6fi,A6fi,D6fg,G6ff u9Qo78r,rcmc,u619,xb7i,A4j0,D4iz,G4ix,J4ix,M4ix,P3hi,S2gx,V2tl,Y2mu,#2mu,&2mu uaQo4tl,r4tl,u4tl,x4ac,A4ac,D3ux,G3ux,J3ux,M3ux,P3ux,S3i9,V3ux,Y3uu,#3uu,&4ac ubQo5sc,r5sc,u5sc,x5sc,A9n9,D9n9,G9n9,J9n9,M9n9,P7ps,S7pr,V7pr,Y7pr,#7pr,&7pr ucQS668,V99c,Y99c,#99c,&99c udQobko,r9x6,u9x6,xbko,Abko,Dbko,Gbko,Jbko,Mbko,P9x6,S9x6,V9x4,Y9x3,#8oi,&8oi ueQo7pr,r7pr,u7pr,x9n9,A9n9,D9n8,G6fi,J6fi,M6fi,P5if,S5if,V5if,Y5if,#4tl,&4tl ufQo75x,r75x,u75x,x75x,Adb3,D653,G653,J653,M549,P549,Sa8i,V549 ugQo6fi,r6fi,u7pr,x7pr,A7pr,D9n9,G9n9,J9n8 uhQo6tx,r5ox,u49o,x49o,A49o,D3sn,G3sl,J49o uiQx99c,A99c,D99c,G99c,J99c,Maaf,Paaf,Saaf,Vaac,Yaac,#7pr,&7pr ujQM5if,P4to,S4tm,V5sc,Y6m3,#556,&556 ukQA9n9,D7pr,G9n9,Jcux,M903,Pffl,Sffl,Vccf,Yffl,#ffk,&ffi ulQo8ti,r7pr,u7pr,x7pr,A7pr,D7pr,G7pr,J8ti,M8ti,P8ti,Saaf,Vaaf,Yaad,#aac,&aac umQodw0,rbko,ubko,xbko,Abko,Dbko,Gbko,Jbko,Mdw0,Pdw0,Sdw0,Vdw0,Ydw0,#bko,&bko unQo99c,r99c,u99c,x99c,A99c,D99c,G99c,J99c,M99c,P99c,S99c,V99c,Y99c,#7pt,&7pr uoQo4tl,r4tl,u4tl,x6fi,A6fi,D6fi,G6fi,J6fi,M6fi,P6fi,S6fi,V6fi,Y7pr,#7pr,&7pr upQo48u,r48u,u48u,x48u,A48u,D90u,Gdsr,J48u,M48u,P4rz,S48u,V4rx,Y4rx,#5gi,&5gi uqQoffl,rcci,uccf,xaaf,A7pr,D7pr,G7pr,J6m3,Mbko,P99c,S99c,V99c,Ybko,#bko,&bko urQoh0r,rh0r,uh0r,x6t3 usQVjai,Yjag,#jaf,&jaf utQP7pu,S7pu,V7pr,Y7pr,#7pr,&7pr uuQo6y0,r6y0,u556,x556,A6ux,D669,G4mo,J4mo,M556,P556,S556,Vcci,Ycci,#ccf,&ccf uvQo8n9,r4bo,u4bo,x4bn,A8n9,D7xc,G7xc,J7xc,M4r6,P4r6,S4r6,V5a9,Y5a9,#5a9,&5a9 uwQGaac,Jaac,Maac,Paac,S8ti,V8ti,Y8ti,#8ti,&8tg uxQobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x uyQocv0,rcv0,ucv0,xcv0,Ajai,Djai,Gjaf,Jjaf,Mjaf,Pjaf,Sjaf,Vjaf,Yjaf,#jaf,&jaf uzQo7b0,r7b0,u8rl,x7b0,A7b0,D7b0,G7b0,J7b0,Mcix,P7b0,S7b0,V7b0,Y7b0,#7b0,&8rl v0Qobko,rbko,ubko,xffl,Ajai,Djag,Gjaf,Jjaf,Mjaf,Pjaf,S9n9,V9n9,Y7pr v1Qrjaf,ujaf,xjaf,Acv0,Dcv0,Gcv0,Jcuy,Mcux,Pcux,S9n9,V9n9,Y9n9 v2Qo4tl,r4tl,u4tl,x6fi,A6fi,D6fi,G6fi,J6fi,M6fi,P6fi,S6fi,V6fi,Y7pr,#7pr,&7pr v3Q&cuz v4Qu3ir,x5vc,A5vc,D5vc,G5vc,J5vc,M516,P4ei,S4ei,V5a6,Y61c,#4p3,&4p3 v5QM5sc,P559,S556,V556,Y5sc,#556,&556 v6Qokfc,r14ul,ukfc,xkfc,Akfc,Dkfc,Gkfc,Jkfc,Mkf9,Pkf9,Skf9,Vkf9,Ykf9,#14ul,&kf9 v7Qol7x,rl7x,ul7x,xl7x,Al7x,Dl7x,Gl7x,Jl7x,Ml7u,Pl7u,Sl7u,Vl7u v8QAccf,Dccf,Gaac,Jaac,Maac,Paac,S8ti,V8ti,Y8ti,#8ti,&8ti v9Qobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x vaQo9n9,r9n9,u9n9,x9n9,A9n9,D9n9,G9n9,Jcv0,Mcux,Pcux,Scux,Vcux,Ycux vbQo75f,rcgi,u5yi,xb2c,A4gx,D4gx,G4gx,J4gu,M4gu,P3fx,Y2ll,#2ll,&2ll vcQo20ao,r4kx,u3yx,x493,A4kx,D4yl,G4yl,Jatp,M5yc,P5eu,S5eu,V5yc,Y5yc,#5yc,&7fx vdQGhiq,Jqyc,Mmgl,Pj3c,Sell,Vell veQM903,Pffl,Sffl,Vccf,Yffl,#ffk,&ffi vfQM8ti,P8ti,Saaf,Vaad,Yaac,#aac,&aac vgQobko,r9x6,u9x6,xbko,Abko,Dbko,Gbko,Jbko,Mbko,P9x6,S9x6,V9x4,Y9x3,#8oi,&8oi vhQo7pu,r7pu,u7pu,x99c,A7ps,D6m3,G6m3,J6m3,M6m3,P7pr,S7pr,V99c,Y99c,#7pr,&7pr viQoppx,rppx,uppx,xppx,Auv6,Duv6,Guv6,Juv3,Muv3,Puv3,Suv3,Vppx,Yppx,#ppx,&n5c vjQoa0x,ra0x,ua0x,Add9,Ddd9,Gdd9,Jdd9,Mxf3,Pxf0,Sxf0,Vxf0,Yk1u vkQobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x vlQr1pr,u3fi,x333,A333,D333,G2t0,J2t0,M2t0,P2t0,S2t0,V2oo,Y2oo,#2om,&2kl vmQu7pu,x7pu,A7pu,D99c,Gbko,Jbko,Mdi4,Pdi3,Sdi3,Vdi3,Ydi3,#di3,&di3 vnQu6ec,x4ql,A4ql,D4ql,G5or,Jbdi,M84i,P73x,S73x,V565,Y3k0,#3k0 voQobo9,rncf,uel9,xel9,Ael9,Del9,Gel9,Jel9,Mcrl,Pbo8,Sbo6,Vjgc,Yjgc,#1md0,&1md0 vpQPdi5,Sdi3,Vdi3,Ydi3,#asx,&asx vqQon5c,rn5c vrQocv0,rcv0,ucv0,xcv0,Acv0,Dcux,Gcux,Jcux,M9n9,Phd0,Shd0,Vhd0,Yccf,#ccf,&ccf vsQolgu,raqf,uaqf,x8l6,A8l6,D8l6,G8l6,J8l3,M9ji,P9ji,S9ji,V9ji,Y9ji,#75l,&75l vtQo6y0,r6y0,u5sc,x5sc,A5sc,D5sc vuQo5if vvQu3ir,x5vc,A5vc,D5vc,G5vc,J5vc,M516,P4ei,S4ei,V5a6,Y61c,#4p3,&4p3 vwQM4to,P4tl,S4tl,V4tl,Y4ac,#4ac,&4ac vxQo6m3,r6m3,u6m3,x5sc,A6m3,D5sc,G5sc,J6m3,M7pu,P7pu,S7pu,V7pr,Y7pr,#7pr,&7pr vyQo559,r5sc,u558,x5sc,A5sc,D556,G556,J5sc,M5sc,P556,S556,V556,Y5sc,#5sc,&5sc vzQo48u,r48u,u48u,x48u,A48u,D90u,Gdsr,J48u,M48u,P4rz,S48u,V4rx,Y4rx,#5gi,&5gi w0Qo4mo,r4mo,u4mo,x559,A559,D556,G556,J556,M556,P556,S556,V5sc,Y5sc,#6m3,&6m3 w1Qo99c,r99c,u99c,x99c,A99c,D99c,G99c,J99c,M99c,P7pu,S7pu,V7pr,Y7pr,#7pr,&7pr w2Qo7pu,r7pu,u7pu,x7pu,A7pu,D7pr,G7pr,J7pr,M7pr,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr w3Qo8n9,r4bo,u4bo,x4bn,A8n9,D7xc,G7xc,J7xc,M4r6,P4r6,S4r6,V5a9,Y5a9,#5a9,&5a9 w4Qo4mo,r4mo,u4mo,x4mo,A4mo,D47i,G47i,J47i,M4mo,P4mo,S4mo,V559,Y557,#556,&556 w5Qo99c,r99c,u99c,x99c,A99c,D99c,G99c,J99c,M99c,P7pu,S7pu,V7pr,Y7pr,#7pr,&7pr w6Qoaaf,raae,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,Maac,P8ti,S8ti,V8ti,Y7pr,#6fi,&6fi w7Qo6fi,r6fi,u6fi,x6fh,A7pr,D7pr w8Qo2kl,r2kl,u3ux,x3ux,A3ux,D3uu w9Qx5sc,A9n9,D9n9,G9n9,J9n9,M9n9,P9n9,S9n8,Vbko,Y9n6,#9n6,&9n6 waQr5sc,u5sc,x559,A559,D557,G556,J556,M556,P556,S556,V556,Y4mo,#4mo,&47i wbQu5if,x5if,A5if,D5if,G5if,J4ac,M5if,P4tl,S5if,V5if,Y4tl,#3ux,&3uv wcQxcv0,Acv0,D9n9,Mcv0,Pcux,Scux,Vcux,Y9n9,#7pr wdQukkr,xkkr,Abko,Jffl,Vffk,Yffi weQxbko,Affl,Dn5c,Gn5c,Jn5c,Mffl,Pffl,Sffl,Vn5c,Yffk,#ffi,&ffi wfQo6xc,r6xc,u6xc,x6xc,A5xo,D5xo,G5xo,J5xo,M570,P4m9,S4m8,V98f,Y4m6,#570,&570 wgQo7pr,r7pr,u6m3,x5sc,A556,D556,G556,J556,M47i,P4mo,S4mo,V3k9,Y3k9,#3k9,&3k8 whQo6n9,r6n6,u6n6,x7dr,A5jc,D6bu,G6bu,J7dr,Migi,Pigi,Sigi,V10wx,Yigi,#7dr wiQo205r,r4kl,u3yl,x48u,A4kl,D4y9,G4y9,Jat0,M5xx,P5ei,S5ei,V5xx,Y5xx,#5xx wjQo7pu,r7ps,u7pr,x7pr,A4mo,D4mo,G4mo,J4mo,M4mo,P4mo,S4mo,V4mo,Y4mo,#4mo,&4mo wkQVffl,Yd88,#d86,&d86 wlQo5mp3,r5tsl,u60e3,xaubt,A7tc0,D8db0,Ga2xo,Jbaii,M8ut0,P9du3,S7c0u,Vcxnl,Yfku9,#byq9,&5uwx wmQoe7x,re7x,ue7x,xe7x,Ae7u,D9h9,G9h9,J9h9,Miyi,P1pm6,Sdnf,Vbdi,Y9r0,#9r0,&9r0 wnQAa7f,Da7f,Gsko,Ja7d,Mhux,Pa7c,Sa7c,Va7c,Y64f,#64f,&64f woQoiio,riio,uiio,xiio,Aiio,Diio,Giio,Sllr,V100c,Y12kx,#10nf,&14ic wpQo8oi,r8oi,u8oi,x8oi,A8oi,D8oi,G8oi,J8oi,M9x6,P8oi,S9x6,V9x6,Ycuy,#d86,&d86 wqQo5sc,r5sc,u5sc,x5sc,A5sc,D5sc,G5sc,J9n9,M6m3,P5sc,S6m3,V6m3,Y7pt,#6m3,&6m3 wrQoanx,ranx,uanx,xanx,Aanx,D3pc,G7v9,J460,M4rf,P5k0,S5k0,V6o0,Y6nx,#anx wsQx4tr,A4tr,Db9c,Gdsc,J7cr,M7cr,P7cp,S7co,V8ku,Yaal wtQA903,Dccf,G903,J99c wuQA8hl,D8hl,G8hl,J8hl,M8hl,P8hl,S8hl,V8hi,Ygz3,#8hi,&8hi wvQA99c,D99c,G99c,J99c,M99c,P99c,S99c,V99c,Y99c,#99c,&99c wwQPh5b,Syal,Vppx,Yppx,#ppx,&ppx wxQPn5c,Syq0,Vn5c,Yhd0,#hd0,&n5c wyQY558,#556,&556 wzQM7pr,Pn5c,Sn5c,Vffl,Yiio,#ffk,&iio x0QYn5c,#yq0,&1aao x1QVn5c,Yn5c,#n5c x2Q&4eq x3Qo7dr,rcyx,ua5f,xilx,Adj9,Da5f,Gceo,J90u,M9l3,Pf3f,S96l,Vdj9,Y9o0 x4QA3,D3,G2 x5Qu3,x3,D3,G3,J1 x6Q#3,&1 x7Qr3,u3,x3 x8Q#3,&1 x9Qu3,x3,A2 xaQG1,J3 xbQ#3,&1 xcQD3,G3,J5 xdQM2 xeQG2 xfQ#6,&4 xgQr3,u3,x3,A3,D3 xhQP3,S6,V6 xiQ#6,&6 xjQD3,G4,J3 xkQP3,S4,V3 xlQr3,u3,x3,A3,D3 xmQP3,S3,V3,Y3 xnQD3,G5,J3 xoQ#3,&3 xpQD1,G3,J3 xqQS3,V3,Y3 xrQr3,u3,x3,A3,D3,G1 xsQG5,J3 xtQY3 xuQu3,x3,A2 xvQM3 xwQA3,D1 xxQP6,S6,V4,Y3,#3,&3 xyQP1,S3 xzQJ2 y0QP9,S7,V3,Y3,#3,&3 y1QP3,V3 y2QS1,V3 y3QD3,G2 y4QP2,V3 y5QS1,V3 y6QM3,P3,S1 y7QM3,P3,S1 y8QA1,D3 y9QM3,P3,S1 yaQ#3,&2 ybQ#3,&3 ycQS3,V2 ydQ#3,&3 yeQD3,G3 yfQS3,V2 ygQS3,V3,Y1 yhQD3,G3 yiQ#3,&1 yjQG3,J1 ykQS3,V3 ylQM3,P3,S1 ymQG3,J1 ynQx3 yoQD1,G3,J3 ypQr3,u2,G3 yqQS3,V2 yrQD1,G3 ysQS3,V2 ytQr3,u2,G3 yuQY3 yvQ#2 ywQS3,V2 yxQ#3,&1 yyQo3,r3,u3,x3,A3,D1,G3 yzQG2 z0Qu3 z1Q#2 z2QD3 z3Qu3,x3 z4Qu3,x3 z5QM3,P3 z6QA3,D1 z7QS3,V2 z8QP6,S3,V3,Y3,#3,&3 z9QA3,D3 zaQG3,J2 zbQS1,V3 zcQA3,D3 zdQA6,D4,G3,J3 zeQY3 zfQo6,r3,u6,x5,A3,D3,G3,J3 zgQ#2 zhQS1,V3 ziQG3,J2 zjQG3,J2 zkQJ2 zlQS3,V3,Y2 zmQ#3,&1 znQr3,u3,x3 zoQ#3,&1 zpQu3,x3,A2 zqQS3,V2 zrQJ3 zsQ#2 ztQr3,u1,x3 zuQr1,x3 zvQ&3 zwQr3,u1 zxQr3,u3,x2 zyQD3,G3 zzQD1,J3 100Qu2,A3 101QS3,V2 102QS3,V3 103QA2,D3,G3,J3 104Q#3,&3 105QP6,S4,V3,Y3,#3,&3 106QM3,P3 107QJ2 108QM3,P3,S2 109QJ3 10aQM3,P3,S1 10bQx2,A3,D3,G3,J3 10cQG3,J3 10dQS2,V3 10eQo3,r3,u3,x3,J3 10fQD3,G2 12yQo3,u3,x3,A6,S3,V6,Y6,#3,&6 12zQo3,r3,u9,x3,A3,D3,G3,J3,S3,V3,Y3,#1 130Qo6,r6,u6,x6,A9,D9,G6,J6,M3,P6,S6,V9,Y6,#3,&3 131Qo3,r3,u3,x3,A3,D3 132Qo3,r3,u3,x3,A3,D6,G6,J6,M6,P6,S6,V6,Y6,#6,&4 133Qo1,r3,u3,x3,A3,D3,G3,J3 134Qu3,x3,A6,D6,G6,J6,M3,P9,S9,V6,Y6,#7,&6 135Qo3,r3,u3,x3,A3,D3,G3,J6,M6,P1,S6,V6,Y3 136Qo3,r3,u3,x3,A3 137Qo9,r6,u6,x6,A6,D6,G6,J6,M6,P8,S6,V6,Y6,#6,&6 138Qr3,u3,x3,A3,D3,G1,J3,V3,Y3,#3,&3 139Qo6,r6,u9,x9,A5,D3,G3,J3,M3,P3,S6,V3,Y3,#6,&6 13aQo3,r3,u3,x3,A2 13bQo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,S3,V3,Y3,#3,&3 13cQo3,r3,u3,x3,D3,M3,P3,S3,V3,Y3,#3,&3 13dQo3,r3,u3,x3,A3,D3,G3,J3,M6,P5,S3,V3 13eQo3,u3,x3,A3,D3,G2 13fQo6,r6,u9,x6,A6,D6,G6,J6,M6,P6,S9,V8,Y9,#6,&6 13gQo6,r6,u9,x9,A6,D3,G3,J3,M6,Pf,S9,Vi,Yc,#6,&8 13hQo3,r2,D3,M3,P3,S3,V3,Y3,#3,&3 13iQo3 13jQu3,x6,A4,D3,G3,M3,P3,S3,V3,Y3,#3,&3 13kQo3,r3,u3,x3,A3,D3,G3,J3,M3,S3 13lQo3,r3,u3,x3,A3,D3,G3,P3,S3,V1 13mQD3,G3,J6,M6,P3,S3,V9,Y3,#6,&3 13nQo2,P3,S3,V3,Y6,#6,&3 13oQo3,r3,u2,P6,S3,V6,Y6,#6,&6 13pQo3,r3,u6,x6,A6,D3,G3,J3,M3,P3,S3,V3,Y3,#3,&1 13qQS3,V3,Y3 13rQo3,r3,D3,J3 13sQo3,r3,u3,x3,A3,D3,G3,J3,M3,P2 13tQo6,r6,u6,x6,A6,D9,G4,J3,M3,P3,S3,V3,Y3,#6,&6 13uQoc,rc,u9,x9,Af,Dc,Gf,Jc,M6,P9,S3,V6,Y6,#6,&6 13vQo3,r6,u3,x3,A3,D3,G3,J3,#3,&3 13wQo6,r6,u6,x6,A3,D6,G9,J3,M6,P6,S6,V6,Y6,#6,&6 13xQr3,u3,x3,M3,P2,S3,V3,Y3 13yQo3,r2,x3,A3,D3,G3,J3,M3,P3,S6,V6,Y3,#3 13zQo6,r6,u6,x6,A4,D6,G6,J6,M6,P3,S6,V6,Y6,#6,&6 140Qo3,r3,u3,x3,A3,D3,G3,J6,M3,P9,S9,V9,Y9,#9,&9 141Qo1,A3,D3,G3,J3,M3,P6,S9,V6,Y3,#3,&3 142Qo3,r3,u3,x3,A3,D3,G6,J3,M6,P6,S6,V6,Y6,#4,&3 143Qo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,S3,V6,Y3,#3,&3 144Qo3,r3,u3,x3,A3,D3,G3,J3,M3,P6,S5,V3,Y3,#3,&3 145Qo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,Y3,#3,&3 146Qo3,r3,u3,x3,V3 147Qo3,A2 148Qo3,r3,u3,x3,A1 149Qo3,r3,u3,x3,A3 14aQo3,r1,A3,D3,G3,J3,M3,P3,S3,#3 14bQo3,r3,u3,x3,A3 14cQA3,D3,G3,M3,P3 14dQu3,x8,A6,D3,G6,J3,P6,S6,Y6,#3,&3 14eQo3,r6,u6,x6,A6,D6,G3,J6,M3,P3,S3,V3,Y6,#3,&3 14fQo3,r3,u3,x3,A1 14gQo1,r3,u3,x3,A3,D3,G3,J3,M3,P3,S3,V3,Y3,#3,&3 14hQo3,r3,u3,x3,A3,D3,G3,J3,M1,P3,S3,V3,Y3,#3,&3 14iQo3,r3,u6,x6,A4,D3,G3,J3,M3,P3,S3,V3,Y3,#6,&6 14jQr3,u6,x3,A3,D3,G3,J6,M3,P3,S3,V3,Y3,#2 14kQo3,r3,u3,x3,A3 14lQo6,r6,u6,x6,A6,D6,G6,J5,M3,P3,S3,V6,Y6,#6,&6 14mQo6,r6,u4,x3,A3,D3,G3,J3,M3,P6,S6,V3,Y6,#6,&6 14nQo6,r3,u6,xc,A6,D3,G3,J3,M3,P6,S6,V6,Y6,#6,&9 14oQo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,S3,V1 14pQo6,r6,u6,x6,A6,D6,G6,J6,M3,P6,S4,V3,Y3,#3,&3 14qQo9,r6,u6,x6,A6,D6,G6,J6,M6,P6,S3,V6,Y3,#3,&3 14rQo3,r3,u3,x1,A3,J3 14sQo3,r3,u3,x3,A3,D3,G3,J3,M6,P6,S6,V6,Y6,#6,&3 14tQu3,x3,A3,D3,G3,J3,P3,S2,Y6,#6,&6 14uQo3,r6,u3,x1,G3,S3,&3 14vQo3,r3,u6,x3,A6,D4,G3,J3,P3,S3,#3 14wQo5,r3,u3,x3,A3,D3,G6,J3,M3,P3,S3,V3,Y3,#3,&3 14xQo3,r6,u6,x6,A3,D3,G4,J6,M3,P3,S3,V3,Y3,#3,&3 14yQo3,r2,A3,D3,G3,J6,M6,P3,S3,V3,Y3,#3,&3 14zQx3,A3,D3,G3 150Qo6,r6,u3,x3,A6,D6,G3,J3,M9,P3,S3,V3,Y3,#3,&3 151Qo3,r6,u6,x6,A6,D6,G3,J3,M3,P3,S3,V3,&5 152QM6,P6,S3,V3,Y3,#3,&3 153Qo3,r3,D3,G3 154Qo3,r3,A3,D3,G3,V3,Y3,#1 155Qo3,u3,x2,G3,J3,P3,S3,V3,Y3,#3,&3 156Qo6,r7,u6,x6,A6,D6,G6,J6,M6,P9,S6,V6,Y6,#6,&6 157Qo6,r6,u6,xb,A6,D6,G6,J6,M6,P6,S6,V6,Y6,#6,&6 158Qr3,u3,x3,A3,D3,G3,M2 159Qo3,r3,u3,x3,A3,D3,G3,J3,M6,P6,S3,V3,Y6,#6,&5 15aQo9,r9,u9,x9,A9,D9,G9,J6,M6,P6,S6,V6,Y6,#6,&6 15bQo3,r3,u3,x3,A3,D3,G3,J3,M3,P2,V3,Y3,#3,&3 15cQo2,u3,A3,D3,G3,J3,V3 15dQo3,r6,u3,x3,A3,D3,G3,J8,M6,P6,S3,V6,Y6,#6,&6 15eQo3,r3,u3,x6,A6,D3,G3,J3,M3,P6,S6,V6,Y4,#3,&3 15fQo3,u3,x3,G3,Y3 1ds~0- 1dt~0M 1du~0- 1dv~0- 1dw~0- 1dx~i- 1dy~pZ 1dz~0- 1e0~3- 1e1~0- 1e2~0- 1e3~O- 1e4~b- 1e5~*- 1e6~0y 1e7~0Q 1e8~M- 1e9~uY 1ea~cG 1eb~o- 1ec~0- 1ed~0- 1ee~SX 1ef~wC 1eg~S- 1eh~0- 1ei~0- 1ej~IZ 1ek~!- 1el~T- 1em~Z- 1en~E- 1eo~u- 1ep~9- 1eq~0- 1er~q- 1es~0- 1et~0- 1eu~0d 1ev~00 1ew~0- 1ex~0- 1ey~P- 1ez~N- 1f0~0- 1f1~U- 1f2~7- 1f3~00 1f4~4- 1f5~00 1f6~00 1f7~0- 1f8~3- 1f9~d- 1fa~00 1fb~0T 1fc~00 1fd~0- 1feDq1,w1,C1,I1,O1,U1,!1 1ffDq1,w1,C1,I1,O1,U1,!1 1fgDq1,w1,C1,I1,O1,U1,!1 1fhDq1,w1,C1,I1,O1,U1,!1 1fiDq1,w1,C1,I1,O1,U1,!1 1fjDq1,w1,C1,I1,O1,U1,!1 1fkDo1,s1,x1,E1,J1,V1 1flDo1,x1,E1,J1,Q1 1fmDs1,x1,E1,J1,Q1 1fnDs1,x1,E1,J1,Q1 1foDs1,x1,E1,J1,Q1 1fpDs1,E1,J1,Q1,V1 1fqDt1,A1,F1,L1,S1,X1,%1 1frDt1,A1,F1,L1,S1,X1,%1 1fsDt1,A1,F1,L1,S1,X1,%1 1ftDt1,A1,F1,L1,S1,X1,%1 1fuDt1,A1,F1,L1,S1,X1 1fvDt1,A1,F1,S1,X1,%1 1fwDy1,E1,L1,X1,%1 1fxDs1,L1,Q1 1fyD%1 1fzDy1,E1,L1,Q1,X1,%1 1g0Dy1,E1,L1,Q1,%1 1g1Dy1,E1,L1,Q1,%1 1g2Dp1,w1,A1,H1,T1,Z1 1g3Dp1,A1,T1,Z1,(1 1g4Dw1,H1,N1,T1,Z1 1g5Dp1,T1,Z1,(1 1g6Dp1,w1,T1,Z1 1g7Dp1,H1,T1,Z1 1g8Do1,u1,A1,G1,N1,S1,Y1,&1 1g9Do1,u1,A1,G1,N1,S1,Y1,&1 1gaDo1,u1,A1,G1,N1,S1,Y1,&1 1gbDo1,u1,A1,G1,N1,S1,Y1,&1 1gcDo1,u1,A1,N1,S1,Y1,&1 1gdDo1,u1,A1,G1,N1,S1,&1 1geDu1,z1,E1,N1,%1 1gfDu1,z1,E1,N1,%1 1ggDu1,z1,E1,N1,%1 1ghDu1,z1,E1,N1,%1 1giDu1,z1,E1,N1,%1 1gjDu1,z1,E1,N1,%1 1gkDo1,u1,A1,G1,M1,Y1 1glDo1,u1,A1,G1,S1,Y1 1gmDo1,u1,S1,&1 1gnDo1,u1,G1,S1 1goDo1,u1,A1,M1 1gpDo1,u1,A1,M1 1gqDo1,u1,A1,G1,M1,R1 1grDo1,u1,A1,G1,M1,R1 1gsDo1,u1,A1,G1,M1,R1 1gtDo1,u1,A1,G1,M1,R1 1guDo1,u1,A1,G1,M1,R1 1gvDo1,u1,A1,G1,M1,R1 1gwDp1,u1,B1,G1,&1 1gxDu1,B1,G1,N1,Z1 1gyDp1,u1,Z1,&1 1gzDu1,B1,N1,&1 1h0Du1,B1,Z1,&1 1h1DB1,T1,Z1,&1 1h2DC1,H1 1h3DC1,H1 1h4DC1,H1 1h5DC1,H1 1h6DC1,H1 1h7DC1,H1 1h8Dv1,B1,H1,N1,Z1 1h9DB1,H1,N1,U1,Z1 1haDB1,N1,U1,Z1 1hbDB1,H1,N1,U1 1hcDq1,B1,Z1 1hdDv1,U1,Z1 1heDs1,y1,K1,Q1,X1,%1 1hfDy1,E1,K1,Q1,X1,%1 1hgDy1,E1,K1,Q1,X1,%1 1hhDy1,E1,K1,Q1,X1,%1 1hiDs1,y1,E1,K1,%1 1hjDs1,y1,E1,K1,Q1 1hkDD1,J1,P1,V1,$1 1hlDD1,J1,P1,V1,$1 1hmDD1,J1,P1,V1,$1 1hnDD1,P1,V1,$1 1hoDD1,J1,P1,V1 1hpDJ1,P1,V1,$1 1hqDq1,x1,D1,I1,O1,U1,!1 1hrDq1,x1,O1,U1,!1 1hsDx1,I1,U1,!1,)1 1htDx1,D1,I1,U1,!1 1huDx1,D1,U1,!1 1hvDx1,I1,O1,U1 1hwDD1,V1,$1 1hxDD1,V1 1hyDV1,*1 1hzDV1,*1 1i0DV1,*1 1i1DV1,$1 1i2Ds1,y1,K1,Q1,W1 1i3Ds1,K1,Q1,W1 1i4Ds1,y1,K1,Q1 1i5Dy1,E1,K1,Q1 1i6Dy1,E1,K1,Q1 1i7Ds1,y1,K1 1i8Dx3h0,y2bc,zrs,Fdw,G48s,H6y,I2p8 1i9Dq2gh,s15o,E1jk,Frs,Gdw,Irs,Jdw,O24e,R15o,Srs,Uyq 1iaDq24e,rrs,sdw,D2ia,Fdw,R2w6,Z334 1ibDGdw,I2mp,K1jk,L2jo,U3uw 1icDyrs 1idDCrs,Pffk 1ieDt15o,Grs,M50k,Nrs,Ors,T1jk 1ifDPrs,Q4mo,R2p8 1igDvrs,I6y,J1xg,Odw,Prs,T2p8 1ihDq1jk,z334 1iiDz1jk 1ijDqrs 1ikD#rs 1ilDidw,s6y,t4mo,wrs,F4mo,Gdw,Q5eg,Rdw 1imDo2p8,sku,t1cm,urs,w3qq,I3uw,Jdw,R2bc,U11i 1inDi48s,r3uw,Eku,Grs,H334,Idw,P2sp,!6y 1ioDi1cm,t2bc,B1xg,C1qi,R48s,!6y,$rs,%rs 1ipDpdw,wku,D6y 1iqDNdw 1irDu6y 1isDw6y 1itDl1xg,y1xg,E1xg,Fg7c 1iuDk1xg,q1xg,y1xg,z1xg,F1xg,R2jo,$1jk 1ivDN2p8,O2p8,!5sc 1iwDlrs,t1xg,C1xg,E1xg,N1xg 1ixDjrs,y3uw,S15o,%34y 1iyDD15o,W15o,#15o 1izDE2jo 1j0Dv104,I10d 1j1Dsrs 1j2DCn5c,D5sc,E1xg,Ojoc,R1xg 1j3Dqwhg,D15o,L2p8,P15o 1j4Dk1jk,q28k,r1xg,C7bw,F1xg,I1xg,L1xg,O19u,P1xg,R19u,S3uw,U37a,X19u 1j5Dj3uw,nrs,q48s,urs,A2jo,Brs,C2p8,Frs,I2mg,Nku,Ors,R15o 1j6DB1xg,Fyq,Hrs,Qdw,Srs 1j7Dq15o,trs,C6y,Fdw,Rdw 1j8Dq2p8 1j9Dv15o,Cdw,I15o 1jaDC2jo,E1g,Nrs,T2p8,Y2p8 1jbDIdw,X2w6 1jcDu15o,G1jk 1jdDzdw,C15o,!rs 1jeDl1jk,u2jo,Qdw,X2p8,(1xg 1jfDp15o,rrs,Eyq,Grs,!1xg,#dw 1jgDKdw,Y1xg,!1xg 1jhD!1xg,$dw,%1xg 1jiD#15o 1jjDV6y 1jkDZ2s 1jlDz15o,Qrs,Rrs,Xdw 1jmDI2bc 1jnDC1xg 1joDEdw,R1jk 1jpDH7609b,Igq81v 1jqD)ammi4,*bbpsb 1jrDJ2ac4,$49oii 1jsDB1si4b 1jtDE13v5h,$2elo,%81ex 1juD)302cn,*1j7bp 1jvDC1d1s,Dcrgm,E2yx9,Fbmyf,Gduet,H12n5s,I1lurj,J3l6pw,K4abk 1jwDw1x3,Bb6yy,C1xg,D7uek,E8rpw,F657w,Gh8qc,Huxko,I1h7qv,J3jvbo,K6yrs 1jxD!si7,#bav8,$aeui,%jesz,&5ul7,(u30n,)1y0l2,*2l6ga 1jyDz1rp9,A29hz,Bfzs4,C14b3,D7elj,E7gwu,F49pz,G6g26,Hcm36,Izer4,Jt9o2 1jzDI5zc2g 1k0DI5z6nb 1k1DJ2czo,#1397,$5qr3,%nkxi 1k2DE2ko7,*azcx 1k3D*azb9 1k4DFlben,Gbvr4,H3vwh,Iah8q,Jck62,K1st 1k5D*1gxfn 1k6D%50udl,&186hy 1k7DJ10y8m 1k8DE7f0z,F8ns 1k9DJ1c5tx 1kaDw2ddq,I10zfq,*lr6z 1kbDx1pjf,I1b66r 1kcDI16los 1kdDw2d72,J12vjb 1keDJgdny,*lzi1 1kfDHmhx 1kgD*1apwe 1khD*lei3";
const DT2 = "1kiD%5qtve,&4e01l,(3pry 1kjDJjbod 1kkD*1p9tq 1klD*ndmm 1kmD)erdr,*hcrh 1knDD59u6,E54kz 1koDvhh2,x5t2v 1kpDFfm8w,Gh5a8,H720f,Jmc08 1kqD!o0sc,#16jav,$12hfq,%2l61t,&5vsn,*md64,+37qo 1krD$1s2b,%bche 1ksDJ2zmr,)3jbc,*12kw 1ktDJ3kvi 1kuDJ2jzn 1kvD(4c9,)fwasx,*uqt9m 1kwDG38he,Igww7z,Jq0s1d 1kxDG378pu,H2v3gx,Iawyi1,Jiiwan,Kd4ou 1kyD(2c2,)5s4es,*dpgd4 1kzDG2eik,H1flzd,I4nqfk,J7pckf,K2qxa 1l0D)4azvp,*3j419 1l1D)24vfd,*59rps 1l2D)39gse,*3kqbe 1l3D)16k2e,*2risx 1l4D%at0m,&4i8a,(b0cq,)ytqk,*20qwu 1l5D)w76v,*2m74s 1l6DIpp,J16w39 1l7D%12,&b8u1,(9z4o,)49,*i5ai 1l8DGjjqj,H5yu8,I3v54u,J451j3,Ki606 1l9DH2fcog,I1i8ct,J358vi,K56yj 1laDU16i42,Vqgg,!1fx9p 1lbD$ah3i 1lcDInz3e,J2tk6u 1ldDIbk07,J1y11p 1leDIiku1,Jnbzj,K1o29 1lfDJ112lz,K4vt6 1lgDI8igx,Jmhhg 1lhDI1yl3,J2eu39 1liDHhwy,Ih8nn,Jys8c 1ljDI958x,J176sn 1lkDH7n7i,Ilzc3,Jmkdl 1llDD20i0t,Err10,Fllz3,G3gtif,Hssht,I4m4ph,J6r77n,K1nos 1lmDH1mdbc,I475ym,Jpwc4 1lnDH17xhy,I42pat,Js5zv 1loD*8a8oo 1lpDC1wfrz 1lqD*1urpt 1lrD)vxk3,*4rom8 1lsD)ex4x,*34z0d 1ltD)w9e1,*143ja 1luD*go0 1lvD*7ps 1lwD(sr0d,)2b1p,*hs39 1lxD*13ipx 1lyD&clql,(9tv2,)40ag,*7ps0 1lzD(lnf4,)3r1fm,*582vn 1m0DH3val5,I1xukx,Jgavy 1m1DHccgl,I146fk,J1uh1z 1m2D)1x2m5,*7it1b 1m3D)wm64,*qzum 1m4D)16f35 1m5D(eegm,)nbtc 1m6D)ocva,*34gc 1m7D)apa5,*apa5 1m8DD2d7k,E1d1oo,Fx1la,G3j4w,Hzhk5,I22grg,J3v5yy 1m9D)1n2ip,*74o79 1maD)1hnua 1mbDJw6qm 1mcD)149w,*hdw6 1mdD)3v0q,*eft1 1meD*3jzyf 1mfD*15vey 1mgD*mjd6 1mhDJ1wj3,)f4ys 1miD)9rua 1mjD*4ks8e 1mkD*277pf 1mlD*itox 1mmD*r9v8 1mnDJbz9i,*5km8 1moDJ983x,*7ps0 1mpDD4jx7,H4c7y 1mqDJ3n1m 1mrDIn7i9,J2qgix,)1csd2,*3apqm 1msDBbavy,Ipn1f,J1v476,)1gnnr,*3o1d3 1mtD)91yr,*4q348 1muDJs807,)13vey,*2sdio 1mvDIfp9f,J1my1j,)176z4,*14e7p 1mwDv1xg,D1xg,J1xg,Q1xg,#1xg 1mxDB334 1myDN1xg,%dw 1mzDB5sc 1n0Dqyq,%dw 1n1Dwku,Uku 1n2Dsdw,Pdw,!dw 1n3Dsrs,Edw 1n4D#1xg 1n5Ds3uw,E3uw,N1xg,V1xg 1n6D(rs 1n7DD1e,E2s,G9q,H1e,I3j,J46,K6y 1n8DF12kw,R7ps,X12kw 1n9Dtdw,Fdw,Rdw 1naDx3uw,F3uw,O3uw 1nbDI6y 1ncDprs,trs,Fdw,Rdw 1ndDzku 1neDtrs,B1xg,Frs,Jrs,N3uw,V46,Y3uw 1nfDzdw 1ngDY1xg 1nhDp6y 1niDUdw 1njDY1xg 1nkDzlfls,Flfls,Ilfls,Rlfls,Ulfls,!lfls,(lfls 1nlDzlfls,Aapsw,Clfls,Hlfls,Olfls,Ulfls,!lfls,(lfls 1nmDQ16v7k,W5cwg,Z5cwg,$255s,(9ixog,)230m8 1nnDH16v7k,Qapsw,)1satc 1noDJlfls,Z5cwg 1npDt5cwg,B5cwg,W5cwg 1nqDHe9yf,Iiv2e 1nrDJ255s,Y255s,)255s 1nsDw255s,U255s 1ntDz255s,G5cwg 1nuDH37qo 1nvD&lfls 1nwDE255s,P1lvc 1nxDA255s,P1lvc 1nyDD255s,P1lvc 1nzDE255s,O1lvc 1o0Dy1lvc,Hapsw,O6fhc,X4abk,&5cwg 1o1Do5cwg,v93xk,z7579c,E2z60w,F2z60w,G2z60w,H2z60w,I2z60w,J6jrnk,P2dqf4,X8c2gw,%fw9 1o2Do9p7,p9p7,q9p7,r9p7,s9p7,t9p7,u9p7,v9p7,w9p7,x9p7,y9p7,z9p7,A9p7,B9p7,C9p7,D9p7,E9p7,F9p7,G9p7,H9p7,I9p7,J9p7,K9p7,L9p7,M9p7,N9p7,O9p7,P9p7,Q9p7,R13gc,S13gc,T13gc,U13gc,V13gc,W18o4,X18o4,Y18o4,Z18o4,!18o4,#18pf,$18o4,%18o4,&18o4,(2acs,)18om 1o3DX4abk,$255s,(5cwg 1o4DE255s,M255s 1o5DFapsw,#3kuw,$153bk,%7z85,&fxqa,(11qkm,)zkad 1o6DI255s 1o7D&12kw 1o8Ds5cwg,u12kw,C10fq8,J1yr,Yapsw 1o9Ds5cwg,y12kw,C10fq8 1oaD#lfls,&lfls 1obDp255s,Capsw,Hapsw 1ocDz12kw 1odDv2og8,y8kn4,Glfls,J1c840,L255s,Vg2pc,Xlfls,Zapsw,)1satc 1oeDo5cwg,v2og8,yapsw,Flfls,G5sc,Jw5eo,L5cwg,Vlfls,Xqsi8,Zapsw,)1hl0g 1ofDQlfls 1ogDJ5cwg 1ohD(uv4 1oiD!255s 1ojDq1xg0,s4zec,t2hwp,u255s,vfjew,wlsd6,xex44,y3s1u,z12kw,Arv34,B8gs8,C5u5z,Dpjn3,Elqr,F4abk,Gcnbo,H1penc,I20pji,Jydoh,K12u5,Lu8o,M4kw,Niuo,Ofws,Ppvr,R18jh,Tr08,V7lx4,Wffk,X2cvk,Yjag,Zdo,!jag,$ffk,%2gqg,&12kw,(2aps,)bko 1okDIh5a8,Jbsds,Ljag 1olDG255s,!jag 1omDNlfls 1onDzhd0 1ooDy2z60w,z987vk,Eevu4b,Ldoyww,O8xi2o,P2z60w,R2z60w 1opDzw5eo,Llfls 1oqDzw5eo,Llfls 1orDHlfls 1osDzapsw,Oapsw,&apsw 1otDzapsw,Oapsw,%apsw 1ouDzapsw,Papsw,#apsw 1ovDCapsw,Papsw 1owDT4abk,(5cwg 1oxDI6jrnk,Uevu4g,X2z60w 1oyDDcuyo,Iapsw,J4abk 1ozDors,zlflr,Alfls,Blfls,Clfls,Dlflr,Elflr,Flflr,Glflr,Hlfls,Ilflr 1p0DMlfls 1p1DBlfls,C1hl0g,F2z60w,Jw5eo 1p2DNlfls,Rlfls,Xlfls,#2z60w 1p3Dt5cwg,zg2pc,C5cwg,E7i28,G8kn4,H16v7k,Japsw,Q255s,W4abk,Z255s,!8kn4,&cuyo 1p4Dylfls,Alfls,Ilfls,Q74m,Rapsw,U5cwg,Xg2pc,Zapsw,!lfls,)apsw 1p5DH1satc,Mlfls 1p6Dok4b,pt2u,qrbk,rru7,snsz,tqzd,u20zj,vdt5,w1jq9,x1vto,y1mwd,z4rwvq,B1il7,C1bsr,D1alz,E18z3,F1e4f,G1fx0,H2uge,I7k2,J1sbzv,L1iard,Myjp,N1gd6,O323x,Q16c1,R12xr,Sxwd,Tzlh,U1b9h,V1nx2,W1nfk,X3gzbr,Y14a4,Z19wp,!1c48,#1g60,$1cem,%10a7,&1a4g 1p7Do7iu,p7iu,q7iu,r7iu,s7iu,t7iu,u7iu,wr012,x7iu,y7iu,z7iu,A7iu,B7iu,C7iu,D7iu,E7iu,F7iu,G1hsja,H7iu,I2w5t2,J3pyj4,K7iu,L7iu,M7iu,N7iu,O7iu,P7iu,Q7iu,R7iu,S7iu,T7iu,U1n5fq,V7iu,W7iu,X7iu,Y7iu,!7iu,#7iu,$3f8q8,%7iu,&7iu,(172qe,)nsae,*16v7k 1p8DPlfls 1p9DWlfls 1paDt37qo 1pbDt12kw 1pcCo1satc,M2dqf4 1pdCo230m0,M2dqfc 1peCMd5ogw 1pfCo16v7c,M230mg 1pgColflk,M5cwo 1phCoapso,M5cwo 1piCo7i28 1pjCMlfls 1pkCosz9vc,Maq8s9 1plCo6gso,Mlitj 1pmCMbsds 1pnCoapsq,M3xw00 1poCo16x6j,Mapso 1ppCo16v7k 1pqCM16v7k 1prConkrk 1psCo90axc,Mlu55 1ptCotgyg 1puCMlfls 1pvCM9n80 1pwCo6jrnk,Mhv05c 1pxCorv34 1pyCo5ycte 1pzCo8pkvc,M4430m 1q0Co8yvum,M87grc 1q1CMlfls 1q2Co4emujn,Mdxg0 1q3Cozq0ao,Mtro8w 1q4Cos19dc,M1jsbdr 1q5Co4096h,M1mtm0 1q6Co1satc 1q7Co13ngw 1q8Coqsi8 1q9Coqo7wo,M3vbfc 1qaCo4ki2g 1qbCo4618g 1qcCM16v7k 1qdCo15smo 1qeCol6lpc,M1647c0 1qfCopme0o,M129g5y 1qgCok53wo,M7qq3n 1qhCoe2oqo 1qiCo3s3ow 1qjCoapsw 1qkCo66par 1qlCojifug,M8l5vc 1qmCo3e65c,Moncg 1qnCo2z60w 1qoColfls 1qpColfls 1qqCM1satc 1qrCob93c 1qsTA757a,B757a,C757a,D757a,E7579,F7579,G7579,H7579,I7579,J7579,K7579,L7579 1qtTA3m7i,B3m7i,C3m7i,D3m7i,E3m7i,F3m7i,G3m7i,H3m7i,I3m7i,J3m7i,K3m7i,L3m7i 1quTA1satc,B1satc,C1satc,D1satc,E1satc,F1satc,G1satc,H1satc,I1satc,J1satc,K1satc,L1satc 1qvTA2tjh8,B2tjh8,C2tjh8,D2tjh8,E2tjh8,F2tjh8,G2tjh8,H2tjh8,I2tjh8,J2tjh8,K2tjh8,L2tjh8 1qwTAch7jy,Bch7jy,Cch7jy,Dch7jy,Ech7jx,Fch7jx,Gch7jx,Hch7jx,Ich7jx,Jch7jx,Kch7jx,Lch7jx 1qxTA1p2fj,B1p2fj,C1p2fj,D1p2fj,E1p2fj,F1p2fj,G1p2fj,H1p2fj,I1p2fi,J1p2fi,K1p2fi,L1p2fi 1qyTAyds7,Byds7,Cyds7,Dyds7,Eyds7,Fyds7,Gyds7,Hyds7,Iyds6,Jyds6,Kyds6,Lyds6 1qzTAtx16,Btx16,Ctx16,Dtx16,Etx15,Ftx15,Gtx15,Htx15,Itx15,Jtx15,Ktx15,Ltx15 1r0TArd2z,Brd2z,Crd2z,Drd2z,Erd2z,Frd2z,Grd2z,Hrd2z,Ird2y,Jrd2y,Krd2y,Lrd2y 1r1TAoaca,Boaca,Coaca,Doaca,Eoaca,Foaca,Goaca,Hoaca,Ioaca,Joaca,Koac9,Loac9 1r2TAfl76u,Bfl76u,Cfl76u,Dfl76u,Efl76t,Ffl76t,Gfl76t,Hfl76t,Ifl76t,Jfl76t,Kfl76t,Lfl76t 1r3TA1su3s,B1su3s,C1su3s,D1su3s,E1su3s,F1su3s,G1su3s,H1su3s,I1su3s,J1su3s,K1su3s,L1su3s 1r4TA1wrke,B1wrke,C1wrke,D1wrke,E1wrkd,F1wrkd,G1wrkd,H1wrkd,I1wrkd,J1wrkd,K1wrkd,L1wrkd 1r5TA2rhj7,B2rhj7,C2rhj7,D2rhj7,E2rhj7,F2rhj7,G2rhj7,H2rhj7,I2rhj6,J2rhj6,K2rhj6,L2rhj6 1r6TAl2hk,Bl2hk,Cl2hk,Dl2hk,El2hk,Fl2hk,Gl2hk,Hl2hk,Il2hk,Jl2hk,Kl2hk,Ll2hk 1r7TAc58r,Bc58r,Cc58r,Dc58r,Ec58r,Fc58r,Gc58r,Hc58r,Ic58q,Jc58q,Kc58q,Lc58q 1r8TA1sau,B1sau,C1sau,D1sau,E1sat,F1sat,G1sat,H1sat,I1sat,J1sat,K1sat,L1sat 1r9TA1sau,B1sau,C1sau,D1sau,E1sat,F1sat,G1sat,H1sat,I1sat,J1sat,K1sat,L1sat 1raTAp07f,Bp07f,Cp07f,Dp07f,Ep07f,Fp07f,Gp07f,Hp07f,Ip07e,Jp07e,Kp07e,Lp07e 1rbTA604cm,B604cm,C604cm,D604cm,E604cl,F604cl,G604cl,H604cl,I604cl,J604cl,K604cl,L604cl 1rcTA14q1s,B14q1s,C14q1s,D14q1s,E14q1s,F14q1s,G14q1s,H14q1s,I14q1s,J14q1s,K14q1s,L14q1s 1rdTGb8g7,Hb8g7,Ib8g7,Jb8g7,Kb8g7,Lb8g7,Mb8g7,Nb8g7,Ob8g6,Pb8g6,Qb8g6,Rb8g6 1reTGapsw,Hapsw,Iapsw,Japsw,Kapsw,Lapsw,Mapsw,Napsw,Oapsw,Papsw,Qapsw,Rapsw 1rfTG6g4i,H6g4i,I6g4i,J6g4i,K6g4h,L6g4h,M6g4h,N6g4h,O6g4h,P6g4h,Q6g4h,R6g4h 1rgTG5cwg,H5cwg,I5cwg,J5cwg,K5cwg,L5cwg,M5cwg,N5cwg,O5cwg,P5cwg,Q5cwg,R5cwg 1rhTG1sau,H1sau,I1sau,J1sau,K1sat,L1sat,M1sat,N1sat,O1sat,P1sat,Q1sat,R1sat 1riTGowo4,Howo4,Iowo4,Jowo4,Kowo3,Lowo3,Mowo3,Nowo3,Oowo3,Powo3,Qowo3,Rowo3 1rjTG1dm9k,H1dm9k,I1dm9k,J1dm9k,K1dm9k,L1dm9k,M1dm9k,N1dm9k,O1dm9k,P1dm9k,Q1dm9k,R1dm9k 1rkTA1bf6c,B1bf6c,C1bf6c,D1bf6c,E1bf6c,F1bf6c,G1bf6c,H1bf6c,I1bf6c,J1bf6c,K1bf6c,L1bf6c 1rlTA15z26,B15z26,C15z26,D15z26,E15z25,F15z25,G15z25,H15z25,I15z25,J15z25,K15z25,L15z25 1rmTG1l7r9,H1l7r9,I1l7r9,J1l7r9,K1l7r9,L1l7r9,M1l7r9,N1l7r8,O1l7r8,P1l7r8,Q1l7r8,R1l7r8 1rnTG15cib,H15cib,I15cib,J15cia,K15cia,L15cia,M15cia,N15cia,O15cia,P15cia,Q15cia,R15cia 1roTAg2pc,Bg2pc,Cg2pc,Dg2pc,Eg2pc,Fg2pc,Gg2pc,Hg2pc,Ig2pc,Jg2pc,Kg2pc,Lg2pc 1rpTA9xie,B9xie,C9xie,D9xie,E9xid,F9xid,G9xid,H9xid,I9xid,J9xid,K9xid,L9xid 1rqTA5cwg,B5cwg,C5cwg,D5cwg,E5cwg,F5cwg,G5cwg,H5cwg,I5cwg,J5cwg,K5cwg,L5cwg 1rrTA691v,B691v,C691v,D691v,E691v,F691v,G691v,H691v,I691u,J691u,K691u,L691u 1rsTA1sau,B1sau,C1sau,D1sau,E1sat,F1sat,G1sat,H1sat,I1sat,J1sat,K1sat,L1sat 1rtTAt88g,Bt88f,Ct88f,Dt88f,Et88f,Ft88f,Gt88f,Ht88f,It88f,Jt88f,Kt88f,Lt88f 1ruTApij5,Bpij5,Cpij5,Dpij5,Epij5,Fpij5,Gpij5,Hpij5,Ipij4,Jpij4,Kpij4,Lpij4 1rvTAblyb,Bblyb,Cblyb,Dblyb,Eblyb,Fblyb,Gblyb,Hblyb,Iblya,Jblya,Kblya,Lblya 1rwTA3kln,B3kln,C3kln,D3kln,E3kln,F3kln,G3kln,H3kln,I3klm,J3klm,K3klm,L3klm 1rxTA1sau,B1sau,C1sau,D1sau,E1sat,F1sat,G1sat,H1sat,I1sat,J1sat,K1sat,L1sat 1ryTA2hb0r,B2hb0r,C2hb0r,D2hb0r,E2hb0r,F2hb0r,G2hb0r,H2hb0r,I2hb0q,J2hb0q,K2hb0q,L2hb0q 1rzTA9g8h,B9g8h,C9g8h,D9g8h,E9g8g,F9g8g,G9g8g,H9g8g,I9g8g,J9g8g,K9g8g,L9g8g 1s0TA2zh7,B2zh7,C2zh7,D2zh7,E2zh6,F2zh6,G2zh6,H2zh6,I2zh6,J2zh6,K2zh6,L2zh6 1s1TAob58,Bob58,Cob58,Dob58,Eob58,Fob58,Gob57,Hob57,Iob57,Job57,Kob57,Lob57 1s2TA1satc,B1satc,C1satc,D1satc,E1satc,F1satc,G1satc,H1satc,I1satc,J1satc,K1satc,L1satc 1s3TJ18nie,K18nie,L18nie,M18nie,N18nid,O18nid,P18nid,Q18nid,R18nid,S18nid,T18nid,U18nid 1s4TAch7jy,Bch7jy,Cch7jy,Dch7jy,Ech7jx,Fch7jx,Gch7jx,Hch7jx,Ich7jx,Jch7jx,Kch7jx,Lch7jx 1s5TA1wrke,B1wrke,C1wrke,D1wrke,E1wrkd,F1wrkd,G1wrkd,H1wrkd,I1wrkd,J1wrkd,K1wrkd,L1wrkd 1s6TA14q1s,B14q1s,C14q1s,D14q1s,E14q1s,F14q1s,G14q1s,H14q1s,I14q1s,J14q1s,K14q1s,L14q1s 1s7TA2wb57,B2wb57,C2wb57,D2wb57,E2wb57,F2wb57,G2wb57,H2wb57,I2wb56,J2wb56,K2wb56,L2wb56 1s8TG1dm9k,H1dm9k,I1dm9k,J1dm9k,K1dm9k,L1dm9k,M1dm9k,N1dm9k,O1dm9k,P1dm9k,Q1dm9k,R1dm9k 1s9TA1bf6c,B1bf6c,C1bf6c,D1bf6c,E1bf6c,F1bf6c,G1bf6c,H1bf6c,I1bf6c,J1bf6c,K1bf6c,L1bf6c 1saTA167qo,B167qo,C167qo,D167qo,E167qn,F167qn,G167qn,H167qn,I167qn,J167qn,K167qn,L167qn 1sbTAi7v4,Bi7v4,Ci7v4,Di7v4,Ei7v4,Fi7v4,Gi7v4,Hi7v4,Ii7v4,Ji7v4,Ki7v4,Li7v4 1scTA16qgc,B16qgc,C16qgc,D16qgc,E16qgc,F16qgb,G16qgb,H16qgb,I16qgb,J16qgb,K16qgb,L16qgb 1sdDpjag,z6fhc,J12kw,M37qo,Y37qo 1seDpjag,y37qo,z12kw,Idw,Jdw,K37qo,X37qo 1sfDw6fhc,I4i1c,L7ps,Sjag,V12kw,#12kw,(12kw,)1aao 1sgDy4abk,z12kw,F5cwg,Gn5c,Hbko 1shDyh5a8,F5cwg,G5cwg,K255s,R5w6w,#rs,%300w 1siDy8kn4,F37qo,J255s,Q5cwg,#2og8 1sjDq255s,xjag,D5cwg,F5cwg,P5cwg,Q1xg,Vjag,X12kw,Z9n80 1skDq25xk,x1xg,B3uw,C2og8,O2og8,V9n8,!6fhc,*255s 1slDE37qo,P2og8,Vffk,X12kw,!37qo,&3uw,)15o 1smDp5cwg,z12kw,Sr08,!6fhc,(ffk 1snDs1lvc,E255s,I1xg,L255s,P7ps,Qffk,W255s,)255s 1soDp7i28,s37qo,Capsw,E5cwg,Jjag,Pbsds,!apsw,&5cwg 1spDp7i28,s37qo,Capsw,E5cwg,Jjag,Obsds,!apsw,&5cwg 1sqDp4abk,s3uw,t3uw,xffk,y1xg,D4abk,O4abk,#4abk,%7ps 1srDs2og8,v12kw,xd2,D2og8,O2og8,#2og8 1ssDr2og8,v12kw,C2og8,N2og8,#2og8 1stDqjag,s12kw,t7ps,w12kw,y12kw,zapsw,D5sc,G7ps,J7ps,M5cwg,R7ps,Vjag,!9n8 1suDy12kw,z5cwg,Jdi4,Kjag,M5cwg,R3uw,Vjag,$jag,)jag 1svDp255s,s255s,t12kw,E37qo,F255s,Gjag,H3r14,J12kw,P81co,T5cwg,U255s,V255s,Y5cwg,#jag,$5cwg,%4abk,)37qo 1swDp4abk,r12kw,D6yrs,E255s,G255s,Hjag,J12kw,L255s,M9fi8,S3uw,X7ps,Y5cwg,#4abk,$5km8,%5cwg,&12kw 1sxDo37qo,q255s,sjag,v2og8,xjag,Djag,E1tl4,F3blk,G1lvc,H12kw,I1lvc,N5w6w,Ojag,P7ps,Rg2z,Y5cwg,!12kw,#7i28,&4abk,)6r20 1syDp12kw,q2cvk,Ejag,F2og8,Gjag,Hjag,Ljag,M5cwg,N10vx,T7ps,V4abk,Y3c4x,#37qo,&37qo,)5w6w 1szDp12kw,q255s,wjag,xjag,D21aw,F1lvc,Gjag,H12kw,I3uw,M5cwg,N7ps,Y255s,$3fgg,)300w 1t0Dp255s,q12kw,Dr08,E1lvc,F12kw,Jjag,S2og8,U255s,!255s,$37qo,)255s 1t1Drr08,x4abk,Djag,F255s,T255s,#3uw,&jag,)255s 1t2Dr12kw,v255s,xffk,C255s,I12kw,Jjag,O255s,$255s 1t3DJ255s,L255s,R12kw,Tjag,%5cwg 1t4DJ4abk,L4abk,(2og8 1t5Du12kw,C12kw,G255s,H12kw,O255s,Pjag,U7ps,Xbko,#5cwg,$yq0 1t6Du290o,I2sb4,K2og8,Wjag,X2og8,%7ps 1t7Dqapsw,Capsw,Gffk,J3uw,Olfls,Papsw,!apsw,(apsw 1t8Drapsw,Capsw,Ejag,J3uw,Papsw,Wapsw,!apsw,(12kw 1t9Dr1lvc,sbko,y12kw,D2og8,Qjag,R255s,!jag,#255s,&12kw 1taDs6fhc,vuv4,zapsw,C7ps,H7ps,J51bs,N5cwg,Q7ps,U12kw,V37qo,X4abk,Z5cwg,%37qo,&255s,(12kw,)255s 1tbD%8kn4,&4abk,(8kn4,)5cwg 1tcDo3uw,p255s,xjag,z2og8,D1i0g,I255s,J3uw,L255s,N7ps,T255s,W255s,X2cvk,*5cwg 1tdDq3uw,s5sc,t12kw,z4xgw,A255s,K255s,Q12kw,S7ps,T12kw,V3uw,W255s,!7ps,$bko,(2og8,)12kw 1teDsjag,t3uw,w5cwg,A7bw,C48s,I2cvk,U7ps,V255s,Y1pq8,&255s,*7ps 1tfDt5cwg,y255s,z7ps,D5cwg,F1e5k,J7ps,Kffk,R5w6w,Ujag,X5sc,!5cwg,$12kw,%7ps,(7ps 1tgDr5cwg,D5cwg,E7ps,Jbko,U12kw,!5cwg,$5sc 1zmDW1 1znD!1 1zoDs1 1zpDM1 1zqDq1 1zrDR1 1zsDR1 1ztDF1 1zuD!1,$1 1zv~EE 1zw~XX 1zx~MS 1zy~II 1zz~OO 200~tM 201~ww 202~AS 203~pM 204~FR 205~SS 206~GG 207~FF 208~DD 209~rr 20a~YY 20b~FK 20c~rt 20d~LL 20e~ww 20f~R& 20g~II 20h~ww 20i~tt 20j~YY 20k~tt 20l~yy 20m~nn 20n~p% 20o~OO 20p~YY 20q~## 20r~XX 20s~sz 20t~kk 20u~EO 20v~uP 20w~rr 20x~wY 20y~sR 20z~QQ 210~P$ 211~tt 212~ww 213~pw 214~AA 215~tR 216~qq 217~%% 218~IX 219~YY 21a~FF 21b~yN 21c~LL 21d~SS 21e~GG 21f~ss 21g~QU 21h~uu 23mDo1,p1,t2,v1,x6,y1,z1,A2,B2,G3,H1,I1,J2,Q1,T1,U3,X3,Z1,!2,#1,&2,(1,)1,*1 23nDv1,J1,U1 23oDp1,q3,t3,v1,x4,y1,z1,A3,B2,C3,E1,F1,G1,H2,I1,J1,T1,U2,X3,#2,&1,(2 23pDo1,s1,u1,v2,x1,B1,C1 23qDp2,q1,r1,v1,y1,C1,D3,R1,U1,$1,%2,&1 23rDp1,q1,t2,x3,y1,A3,B1,C1,F1,G2,H1,I1,K1,U3,X3,!1,#1,&2,*1 23sDC1,D3,R1,S1,&1,*1 23tDT1,Z1 23uDq1 23vD+1 23wDR2,(1,)1 23xDA1 23yDq1,r1,x1,C1,D1,I1,U1,Y1,(2 23zDA1,B1 240Dt1 241Ds1,L1 242Dt1,G1 243DG1 244DJ1,$1 245DK1,U1,X1,!1 246DA1 247Dz2 248Dq1,C1 249Dx1,J1,K2,T1,!1,&1,*1 24aDo2,D2,!1,$1,%1 24bDw1,C1 24cDr1,B1,S1 24dDw1 24eDw1,y1,H1,R1,T1 24fDS1 24gDD1,*1 24hDB1,Q1 24iDI1,L2 24jDq1,x1,z1,K1,#1 24kDC1,K1 24lDE1 24mDB1 24oDD2,S1,#1,&1 24pDv1,C1,G1 24qDp1,q1,r1,A1,D1,R1 24rDp1,q1,s2,t1,u2,v4,x1,y1,B1,C1,E1,F1,H1,U2,X3,&3,)1,*1 24sDo2,p1,q1,r1,t1,u1,v1,B1,C1,D1,F1,R1,U2,!1,%1,&2 24tDx2,y1,B3,D1,I1,U1,X1,&1 24uDq2,t1,u2,x1,y1,D2,J1,R1,$1 24vDs1 24wDy1 24xDv1,C1,J1,U3,&1,(1 24yDp2,q1,r1,v2,x1,D3,Q2,U4,!1,%1 24zD(1 250DD1,S1 251DB2,S1 252Dq1,B1,S1,Z1,%1 253Ds1,J1 254Dr1,u1,v1,x1,B2,C1 255Do1,x2,B2,J1,T1,U1,!3,#1,*2 256Dt1,z1,D1,E1,J1,U1,X1,$1,&1,*1 257DA1,B2,C1,D1,E1,F1,H1,K1,U2,#1,)2,*1 258DR1,T1 259Dt1,E1 25aDD1,G1,)1 25bDz1,G1 25cDA2,C3 25dD!1 25eDD1,J1,S1 25fDo2,r1,u1,v1,x1,B2,C1,F2,G1,H1,M1 25gDu2,C2 25hDw1,C1,$1 25iDy1,$1,*1 25kDA1,O1 25lDJ1,K1,)1 25mDx2,z1,S1,Z1,*1 25nDG1 25oDu1,G1 25pDY1 25qDC1 25rDB1 25sDx1,C1,J1 25tD*1 25uDP2 25vDt1 25wDw1 25xDY1,#1 25yDH1 25zD&1,+1 260DD1 261Dx1 262D#1 263DE1 264DJ1 265Dw1 266Dx1 267Dp1,t1,B1 268Dt1,z1,E1 269DC1 26aDI1 26bDD1 26cDB1,%1 26dDS1 26eDs1,z1 26fDD1 26gDr1 26h~rz 26i~uG 26j~qy 26k~sG 26l~CC 26m~pB 26n~ww 26o~zz 26p~zF 26q~wH 26r~sD 26s~pD 26t~ot 26u~ww 26v~FF 26w~tt 26x~rr 26y~qC 26z~tt 270~tt 271~qq 272~GG 273~tt 274~zz 275~ps 276~wH 277~FF 278~qH 279~DD 27a~qA 27b~vv 27c~BB 27d~su 27e~vv 27f~GG 27g~ww 27h~FF 27i~sH 27j~pD 27k~tE 27l~qE 27m~CC 27n~oo 27o~pv 27p~GG 27q~oo 27r~ow 27s~oo 27t~AA 27u~GG 28xDy2 28yDR1 28zDm1,v2 290Dv3 291Dp1,w1 292Do1 293Dp1,s1,t1,z1 294Dn1,t1,z1 295Dt2,v1,y1,z2,D2,G1,I1,L1,M2,N1,R1,S1,U1,V2,X1,&1,*1 296DO1,S1,W1,*1 297Dn1,o1,q2,t2,w2,z2,C2,F2,L1,U1,V1,(3,)5 298Dn2,o2,q2,t1,w1,z1 299Dz2 29aDz2 29bDF1,N2,P4,X1,Z1,!1 29cDP2,Q5,V1 29dDA3 29eDA3 29fDoj,po,q5,r5,so,t3,u5,vb,x5,yb 29gDp3,r1,s1,t1,u1,z1,A1,B1,C2,F1,G2,H2,#2,$1 29hDt1 29iDX1 29jD%1 29kDe3 29lDq1,P1 29mDJ1,M1,N1,S1,Z1 29nDJ1,S1,Z1 29oDw1 29pDm1 29qDo6,p5 29rDX2 29sDJ1 29tDp1,v1 29uDI1,S1 29vDI1,S1 29wDq2 29xDE2 29yDs1 29zD!2,)1 2a0D)3 2a1Ds2 2a2Ds1 2a3DC1,F1,J1,R1,V3 2a4DL1,S2,V4 2a5DI1,U1,(1,*1 2a6Dw1,z1,J1 2a7DC2 2a8DO1,P1 2a9DO1,P1 2aaDC1,F2,I2,L2,O2,R2,U2,X2 2abDy1,I1 2acDy1,I1 2adD21 2aeDv4 2afDP2 2agDP2 2ahDN1 2aiD01,A1 2ajDo1,u1 2akDD1 2alDD1 2amDn1 2anDo2 2aoDw1,x1 2apDw1,x1 2aqD#1,$1,%1 2arDS1,Z1 2asDS1,Z1 2atDO1 2auDu1,B1,G3,P1,X1 2avDp4 2awD04 2axD02,j1 2ayDEf 2azDt1,A1,J4,M2,P3,V3 2b0Dw3,y3 2b1Dx1,y1 2b2DM2,S1 2b3DM1,S1 2b4D!1 2b5Dt1 2b6Dn1,q1,t1,w1,z1,C1,F1,I1,L1,O1,R1,X1,!1,%1,)1 2b7Dn3,q3,t3,w3,z3 2b8Dh1 2b9DO1,S2,V2,Y1,Z1,$2,%1,*2,+2 2baDW1,X1,Y1,!1,#2,$2,)2,+1 2bbDW1,X1,Z1,!1,#1,$2,%1,&1,(1 2bcDU1,V1,W1,X1,Y1,*1 2bdD!2 2beD!1 2bfDO3,P2 2djDh1,D2 2dkDD1,*1 2dlDD2 2dmDl1 2dnDD1 2doDU1 2dpD*2 2dqDP1 2drDP1 2dsDP1 2dtD*1 2duDo3,A4,M6,Y7 2dvDo4,A1,M3,Y1 2dwDA3,M4,Y2 2dxDo2,A2,M1,Y2 2dyDM1,Y6 2dzDBf,Fg,H5,T9,Uj,%g,(c 2e0Dsh,Bi,Fc,T9,Ud,%f,(6 2e1Dsb,B6,Fc,T2,U9,%a,(6 2e2DB2,T4,U6,%7,(7 2e3Ds5,B9,F8,H3 2e4DD1,F2,N1,O1,R2,S1,!1,#1,%2,*1 2e5Dt1,F2,H1,N2,R2,S1,T2,(1 2e6Dq1,B1,C1,O1,P1,R2,%2 2e7DC1,N1,P2,U1,#3,*1 2e8Dq1,v1,C1,H1,O1,P1,!1,(1 2e9Dr1,B1,E1,H1,J2,O2,P1,T2,!2,#1,(1 2eaDp1,r1,t1,w1,B1,E1,N2,Z2,#1 2ebDp1,B1,E1,H1,O1,!1,#1,(1 2ecDp1,r1,w1,B1 2edDD1,H1,#1,(1 2eeDu1,v3,E1,T3 2efDE1,T6 2egDv2,E1,F2,T1 2ehDp1,T3,(1 2eiDv1,F1,I1,N1,T1 2ejDr1,E1,J1,P2,Q2,S1,U1,!1,$1,)1,*1 2ekDy2,D1,S1,$1,&1,)1,*1 2elDD1,Q1,U1,!1,$1,&1 2emDE1,J1,P1,!1,&1 2enDQ1,U1,!1,$1,&1 2eoDT4,(2 2epDv2,J1,T1 2eqDH1,(3 2erDr1,T2 2esDv1,H1,J1 2etDE1,N1,P1,Q2,!1 2euDq1,S1,T1,!1 2evDE1,N1,S1 2ewDN1,U1,!1 2exD#1,&1,(1 2eyDq3,B2,C1,P1,!1 2ezDB2,C1,F1,P1,!1 2f0Dq1,B2,F1,P1 2f1DC1,F1,P1,!1,&1 2f2Dq1,C1,P1,!1 2f3Dv1,w1,K1,T1,+1 2f4Dv1,K1,T1,+1 2f5Dv1,K1,T1,+1 2f6Dv1,K1,+1 2f7Dv1,K1,T1 2f8Yoc,A1 2f9Yob 2faYoc 2fbYob 2fcYob 2fdYA7 2feYo8 2ffYcb 2fgYo8 2fhYo7 2fiYoc,M3 2fjYo8 2fkYo8 2flYo8 2fmYo8 2fnYo8 2foYo8 2fpYo8 2fqYo8 2frYo9 2fsYc7 2ftYob 2fuYo7 2fvYo7 2fwYAc 2fxYMb 2fyYAa 2fzYA8 2g0YA7 2g1Yo9 2g2Yo8 2g3Ycc,o2 2g4Ycb 2g5Yc9 2g6YA9 2g7Yo8 2g8Yo6 2g9YA8 2gaYo8 2gbYo8 2gcYcc 2gdYcb 2geYA9 2gfYc8 2ggYo8 2ghYo8 2giYo8 2gjYo8 2gkYAc,M5 2glYA8 2gmDC4 2gnDu4 2goDM4 2gpDJ4 2gqDJ4 2grDCc 2gsDrc 2gtDQ6 2guDQc 2gvDOc 2gwDz2 2gxDz2 2gyD)4 2gzDT2,Xa 2h0Dw4 2h1D%4 2h2DB6,K4 2h3DL6 2h4D+4 2h5D%4 2h6D$c 2h7DRo 2h8D#1 2h9DO8 2haDN4 2hbD)c 2hcD+c 2hdDM4,&4 2heDq4,C4 2hfDQc 2hgDUo 2hhDOc 2hiDB4,C4,G8 2hjDB4 2hkDGc 2hlDA1 2hmD*4 2hnD(4 2hoDZc 2hpDCc 2hqDs6 2hrDR4 2hsDS2 2htD#c 2huDuc 2hvD%6 2hwDL4 2hxD$c 2hyD#c 2hzDIc 2i0DUc 2i1Dr2 2i2DJc 2i3DVc,Zc 2i4DLc 2i5DRc 2i6DS4 2i7D(4 2i8DY4 2i9Dn4 2iaDI4 2ibDI4 2icDr2 2idD&c 2ieDNc 2ifDtc 2igDE4,M4 2ihD(g 2iiDTc 2ijDS4 2ikDwc 2ilDyc 2imDu4,T4 2inDMo 2ioD#c 2ipD!c";
const DT3 = "2iqDYo 2irD!4 2isDIc 2itDCc 2iuDz4 2ivD&c 2iwDRc 2ixDOc 2iyDwc 2izDH4 2j0DH4 2j1Dw4 2j2DY4 2j3DEo 2j4D%2 2j5DG2 2j6Dwc 2j7DSc 2j8Dpc,sc 2j9DO4 2jaD!c 2jbDQc 2jcD&4 2jdDIc 2jeDLc 2jfDX4 2jgDU4 2jhD!c 2jiDQc 2jjDzc 2jkDU4 2jlDxc 2jmD+c 2jnDWo 2joDXe 2jpDwc 2jqD$c 2jrDpc 2jsD+1 2jtD+1 2juD+1 2jvD+1 2jwD+1 2jxD+1 2jyD+1 2jzD+1 2k0D+1 2k1D+1 2k2D+1 2k3D+1 2k4Dq6y,wrs,xrs,zdw,Bdw,Rrs,Srs,Udw,Yrs,Zrs 2k5Dtrs,z1jk,Cdw,Ndw,Ors,Q15o,Udw,!dw,%dw 2k6Dqdw,t1jk,zdw,F2bc,Ors,R2p8,Vdw,X15o,!15o 2k7Dwrs,C2jo,Drs,O2jo,Rrs,Vrs,!2p8 2k8Durs,#2bc,$2bc 2k9Do28k,srs,B53c,C2jo,Frs,M2jo,Y1jk,Zrs 2kaD$8c,%1xg 2kbDt1jk,%rs 2kcDsrs,xdw,Adw,Ddw,Mdw,Tdw,%dw 2kdDq28k,s28k,w1py,B1py,Q2p8,R2p8 2keDq1jk,D1jk,Ors 2kfDqrs,wrs,y1xg,zrs,I2jo,Odw,Rdw,Urs,X1jk,&rs 2kgDurs,Edw,Srs 2khDqrs,Idw,!dw 2kiDI8c,J5k,Ors,Vdw,Zrs 2kjDO2p8,!2p8 2kkDFdw,I1xg,W2p8 2klDqrs,zrs,P1jk,%dw 2kmDq2jo,Crs,Jrs,Y334,%dw 2knDyrs,Jrs,R2p8,$2p8 2koDA6y,S15o,%2bc 2kpDR334,#334 2kqDy6y,B1jk,Frs,Prs,Qrs,X1jk 2krDxrs,Grs,Mrs,Zrs 2ksDyrs,I1jk,Qrs 2ktDt2bc 2kuDR2bc 2kvDzrs,Ahv,B9x,%2bc 2kwDsrs,O1jk 2kxD&2p8 2kyDUrs,!rs,$7ps 2kzDxdw,Fdw,Hyq,I24e,U15o 2l0Dr6y,Sdw,!5eg 2l1DU1jk,!1jk,$rs 2l2Dqqo,E1hd 2l3DM53c 2l4DQdw,Rdw,Xrs,Yrs,!rs,#rs 2l5DUdw,Z15o,&dw 2l6DD6y,Prs,%15o 2l7DVrs,#15o,$15o 2l8DRdw,Y1xg 2l9Dwrs,F15o,%15o 2laDpdw,trs,w6y,E6y,I99 2lbDzrs,!rs 2lcD!2p8 2ldDt6y,z6y,J6y,Rrs,Wdw,!dw 2leDArs,Ddw,Ers,R15o,Wrs,Ydw,Zdw 2lfDq1xg,Brs,F1jk,%1xg 2lgDx53c,I3uw,U7ps 2lhDo1jk,pyq,I1jk,Oyq,Prs,!3uw 2liDB3uw,X2p8 2ljDI19u,K19u,X2p8 2lkDL3uw,X2bc 2llDt15o,Drs,I3h0,Ndw,O15o,!1jk 2lmDz2bc,N2bc,Q334 2lnDz53c,Frs,Sdw 2loD#2p8 2lpD(1xg 2lqD%2p8 2lrDzdw,X2p8 2lsDv3uw,N15o 2ltDArs,U2p8 2luDq1jk 2lvDvrs,y15o,Irs 2lwDpdw,yrs,Jrs,$1xg 2lxDq1xg,vrs,w15o,B3uw,I1xg,M2jo,Y5eg 2lyDq1xg,C3uw,N1xg,!3uw 2lzDq15o,t1e0,G2jo,M15o,O5eg,!3uw 2m0DR334,S2p8,Xrs,$1xg 2m1Dwsx,z15o,Edw,F15o,N2p8,O2p8 2m2DNrs,Y1jk 2m3Dprs,u6y,v1xg,xrs,Ayq,E1qi,U2bc 2m4Do28k,q21m,wdw,ydw,C3bg,)rs 2m5Dqrs,srs,tdw,Bdw,Edw,Fdw,Gdw,Hdw,Idw,K3h,T1xg,!3uw 2m6Dp2jo,G2jo,R4mo 2m7Dtrs,x1jk,Irs 2m8Dtrs,G1xg,N2jo 2m9Dsdw,z6y,A6y,E1jk 2maDp1xg,q53c,F2jo,Rrs,%rs 2mbDq6y,s15o,Brs,Edw,Gdw,Rrs,Xrs,Ydw,Zdw 2mcDqrs,wdw,Bdw,Grs,Pdw,Tdw,Urs,Zrs 2mdDF1jk 2meDE1xg,S1xg 2mfDr15o,wdw,Frs,P15o 2mgDIrs,R1xg,U334,Vdw,Z3uw,%3uw 2mhDprs,w5v4,Ars,B53c,G53c 2miDMasw,X3uw,Y2p8 2mjDI6y,!2p8 2mkDq5k,tdw,z6y,Fdw,I6y,Xrs,%15o 2mlDo1jk,A1jk,Wdw,Xdw 2mmDors,prs,zrs,Grs,Hrs,Trs 2mnDtdw,wdw,xdw,Fdw,Gdw,Idw,Mdw,Zrs 2moDIdw,!1kj 2mpDo15o,rrs,Frs,Irs,U15o,#15o 2mqDrdw,zdw,V1jk 2mrDqrs,s2bc,w1jk,z1jk,Crs,Odw,!1jk 2msDodw,pdw,qdw,rdw,sdw,tdw,udw,vdw,wdw,xdw,ydw,Ddw,Edw,Frs,Gdw,Hdw,Idw,Jdw,Kdw,!1jk 2mtDsrs,H2bc,J1e0,Rrs,Zdw,!dw,#rs,$dw,%dw,&dw 2muDBrs,Irs,Q15o,Y1jk,$rs 2mvDv1xg 2mwD$334,%rs 2mxDErs,F1xg,Hdw,Q1jk,U15o,!2p8 2myDt1xg,z15o 2mzDq1xg,C1xg,U1xg 2n0Dsrs,C15o,Oku,Uku 2n1Dyrs,F1rw,Rrs 2n2Dsyq,zyq,Eyq,Iyq,Nyq,Ors,R24e,Uyq,%1xg 2n3DIrs,V3uw,Xrs 2n4DOrs,!1xg 2n5Du15o,v53c,A1xg,Hrs,M1xg,Prs,Y1xg 2n6Dtrs,w15o,A1xg,Crs,E16h 2n7Dprs,qdw,x1e0,Hrs,Zrs,!rs 2n8DErs,!rs 2n9DO1jk 2naDOdw,Qrs,!dw,&dw 2nbDqrs,x1jk,U1xg 2ncDs15o,z1e0,I1b8,O2jo 2ndDy3uw,Odw 2neDC15o,Odw,R15o 2nfDCrs,R2p8,!2p8 2ngDFdw,Rrs,Xrs,!dw 2nhDG2jo,P15o,!7ps 2niDp2jo,B53c,H1xg,M2jo,Prs,Y5ms,%5k5 2njDO7ps 2nkDq1jk,C15o,M2jo 2nlDwrs,Cdw,Drs,Udw,Xrs 2nmDRrs,X2p8 2nnDxrs,Crs,P15o 2noDtrs,Ers,N3h0,%1jk 2npDQ2bc,!1jk 2nqDp15o,E2bc 2nrDprs,O1xg,%rs 2nsDD4pu 2ntDq28k,s28k,tdw,R1xg,Xrs,%1jk 2nuDv1cm,C15o,R15o,%15o 2nvDq1xg,s6y,wdw,Cdw,Frs,L172,R15o 2nwDsrs,B2bc,I15o,P1xg 2nxDzdw,Kdw,Mrs,N2jo,Odw,P1p4,Z2p8 2nyDq3uw,N334 2nzDo2p8,q3uw,rrs,B2e4,Mrs,N2jo,O2jo 2o0Durs,H1xg,R2jo,S2jo 2o1Dp1jk,z15o,Krs,R15o,Y1jk,%rs 2o2DFa6o 2o3Du2jo,A1xg,F1jk,H3uw,Y1xg 2o4Dp2jo,t2jo,I1xg,U1jk 2o5DV1jk 2o6DUrs,Z1jk 2o7Dp1xg,vrs,zrs 2o8DI2jo,&1xg 2o9DOdw,U15o,%3uw 2oaDqrs,udw,O2bc,Urs,Wrs 2obDt6y,Idw,N6y,Wrs,Zdw 2ocDtrs,Brs,Ers,Jrs,Q1jk,R1jk,%rs 2odDz1jk,L15o,N15o,Q1jk,R1jk 2oeDO334,$2p8,%1jk 2ofDRrs,Zrs 2ogDFdw,O2jo,!2p8 2ohDBrs,Ors,!rs 2oiDq15o,tdw,wdw,zrs,Cdw,Ddw,Fdw,Gdw,I1xg,Lrs,O1xg,P1xg,Rrs,Srs,Udw,Xrs,!1xg,%rs 2ojDq1xg,tdw,C1xg,Fdw,I1xg,O3uw,!3uw 2okDC1xg,I1xg,L1xg,O3uw,R3uw,X3uw,!3uw,%3uw 2olDI2jo 2omDI1xg 2onDt2jo,z15o,Ors,!1xg 2ooDu6y,v6y,Trs,Xdw,%dw 2opDsdw,xrs,Crs,P1xg,Trs,Zdw,!dw,%rs 2oqDq1xg,D1jk,M1xg,P2bc,Y1xg,#rs,$15o 2orDwdw,x6y,B1jk,Idw,Ors,%1jk 2osDr7n0,F2p8,O2p8 2otDs28k,C2jo,O2jo,Z3uw 2ouDO5eg,U3uw,Z5eg 2ovDwrs,Sdw,Udw 2owDurs,Sdw,!dw 2oxDHrs,Jrs 2oyDtdw,Ars,Fdw,Jdw,O1jk,Xrs,%rs 2ozDQ1jk 2p0Do2p8,prs,L2p8,N15o,X2p8 2p1Dpdw,q1xg,F15o,X1xg,%1xg 2p2Dpdw,srs,trs,Bdw,O1jk 2p3DOsx,X1xg 2p4DCrs,V1cm 2p5DS1xg 2p6DJrs,Krs 2p7DS3uw,U1xg,Y3uw 2p8Dsdw,Vrs,!rs 2p9DR6y,Urs,Z1jk,$15o 2paDrrs,v1xg,w5eg,N2bc 2pbDz3uw 2pcDP1jk,%1xg 2pdDq3uw,A3uw,M2jo,Y5eg 2peDq1xg,A3uw,N7ps,!1xg 2pfDq3uw,A3uw,N3uw,!3uw 2pgDr1jk,H15o 2phDO2p8 2piDw1jk,Idw,O2p8 2pjDqdw,rdw,srs,C2jo,Gdw,O1xg,!1xg 2pkDs1xg,D1xg,Q1xg,#1xg 2plDq3uw,C3uw,R3uw,#3uw 2pmDq1xg,w1jk,A1xg,P3uw,Z3uw 2pnDp3uw,A3uw,!3uw 2poDs1jk,F2bc,$1xg 2ppDB5k,I1jk,O1xg 2pqDt6y,z6y,P1xg,U6y,!6y 2prDI6y,N15o,O6y,Rdw,Udw,W2s 2psDsrs,trs 2ptDqrs,Q1xg 2puDQ1jk 2pvDv3uw,Frs,Xasw 2pwDq3uw,s1xg,G7ps,X1jk,!7ps 2pxDM3uw,%7ps,)1xg 2pyDW1xg 2pzDZ3uw 2q0DW7ps 2q1DQyq,Zhd,!hd 2q2DJrs,L5k,M5k,N5k,O230,P5k,Q5k,R5k,S5k,T5k,U5k,V5k,W5k,X5k,Y5k,Z5k,!5k 2q3Dz15o,M6e,N6e,O6e,P6e,Q6e,R6e,S6e,T6e,U6e,V6e,W6e,Xcs,Y6e,Z6e,!6e,#6e,$6e,%6e,&6e,(6e 2q4Dsrs,trs,y15o,zdw,E2bc,Hdw,Ybl,Zbl,!bl,#n6,$bl,%n6 2q5Aq18,si,t7,w1h,x9,y3,z1q,Ap,Be,Cz,E1o,F1x,G4,I1x,J2,O49,Rg,U27,V6,We,X7,Zg,!6j,#63,$1e,%3v,&6,(m,)39 2q6Ao4,p6,q6,r2,s6,t7,u4,w1,zk,A1,B2,C2,D3,E13,F3,G6,H3,I5,J4,K3,L3,M6,Na,O3,P2,Q8,R7,S3,T3,Ug,V9,W3,X5,Z1,!l,#8,$1,%g,&1,(1,)8 2q7Awk,xk,B2m,C4,D4,E4,Fe,Ge,H4,Ie,J4,K4,L4,M3,N3,O3,P3,Q3,R3,S4,T4,U3,V4,W4,X3,)d 2q8Aof,pt,qf,rf,sf,u43,A1g,Bt,C1f,Df,Ef,O1f,Q7,R22,Zf,!18,%18,&22 2q9Aoc,po,qc,rc,sc,u3b,A15,Bo,C15,Dc,Ec,O15,Q6,R1n,Zc,!10,%10,&1n 2qaAo3,pf,q2m,r3,sk,tp,u2,v6,wb,yg,z9,A2l,B4,Ca,D2,F18,G7,Hl,Iz,Jf,M2x,O8,Pb,Ra,S8,Tn,U6,W4,Xp,Y30,Zb,!8,$7,%p,&1s,(n,)1z 2qbAo2,p8,q1c,r2,sb,td,u1,v3,w6,y8,z4,A1c,B2,C5,D1,Fn,G3,Hb,Ii,J8,M1i,O4,P6,R5,S4,Tc,U3,W2,Xd,Y1j,Z6,!4,$3,%d,&x,(c,)10 2qcAq4e,t2q,w12,z12,C2m,E8,Fn,I2b,L12,O4e,R23,Un,X23,Y23,!59,%3s,)2j 2qdAp1k,q18,s1k,v1k,Fm,G1k,H1j,Im,K2h,Mc,P66,U33,Zcc,%b,(x,)33 2qeAo4,p4,qp,r4,s4,tp,u7,v4,w4,x4,y4,z4,Ah,B4,C4,D4,E4,F4,G4,H4,I4,J13,K4,L4,M3,N3,O3,P3,Q3,R4,S1f,T7,Ut,V7,W1f,X1f,Y2n,Z7,!4,#1b,$3,%c,&4,(3,)4 2qfAo14,p1k,v28,w2x,z6p,B6p,C8,D4,E8,F8,G28,X35,!28,#2p,&2t 2qgAo1p,p2e,v3e,w4f,za7,Ba6,Cc,D6,Ec,Fc,G3e,X4r,!3e,#43,&49 2qhD)3ix 2qiDI7b,Jnk,Ogq,!8d 2qjD#1vl 2qkDp121,C241,Nsj,!1l3 2qlDqye,Cye,O20d 2qmDwg7,Ig7 2qnDR1ye,&2sk,)46t 2qoDRk4,&a2 2qpDo7m,p7m,q7m,r7l,s7l,t7m,u7l,v7m,w7m,x7m,y7m,D7m,E7l,F7m,G7l,H7m,I7m,J7m 2qqDEi1,Ftf,H91,Ui3,!167 2qrDx12e 2qsDV2os,Xjd 2qtDA1eh,H9t 2quDO1ig 2qvDR1yd,!1ye 2qwD%4l1 2qxDPzu 2qyDO1cy 2qzDP16g 2r0Dy22a 2r1DA1eh,F14e,Hyc,Y1dr 2r2Dw9r,E9r,F2r,I2y,Oa,U2,%9s 2r3Dzil,Cik,Iik,Oi5,Ri5,Xi5,Yi5,%i5,)i5 2r4DI1uc 2r5DP10a,Ui5,Z1if 2r6DJil,Si5,U92,Yi5 2r7DR3n,Zt4 2r8Dq241,A241,N1l2,!1l3 2r9DRkr,#kr 2raDo241,A241,M1l2,!1l3 2rbDG3iq,X148,!2sj 2rcDZ1q6 2rdDza3,Ha3,Y8a,Z8b,!8b,#8b,$8b,%8b,&8b,(8b,)8b 2reDt3h,u3h,v3h,w3h,x3h,y3h,z3h,A69,B69,C69,D69,E69,F69,G69,H69,I69,J69,K69,L69,M69,N69,O69,P69,Q69,R69,S69,T69,U69,V69,W69,X69,Y69,Z69,!69,#69,$69,%69,&69,(69,)69 2rfDr15o,E15o,Q15o,$1jk 2rgDq7ps,A3uw,Nbko,Z7ps 2rhDB1g3,Fyq,Gyq,Iyq 2riDo1g3,t1g3,w1g3,z1g3,A1g3,D1g3,G1g3,J1g3,M69p,S2et,V2et,Y2et,#2et,&2et 2rjDr7ps 2rkDu7ps 2rlDq1xg,F1xg,R15o,!1xg 2rmDFrs,Srs,%rs 2rnDM3uw,V15o 2roDNrs,!yq 2rpDU2p8,)1jk 2rqDp6y,t1xg,D1xg,T1xg,$1xg 2rrDp48,q48,r48,s48,t6c,u48,v48,w48,x48,y48,z6c,B48,C48,D48,E6c,F48,G48,H48,I48,J48,K6c,L48,N48,O48,P48,Q6c,R48,S48,T48,U48,V24 2rsDqvbs,Avv8,I1jk,My6k,Yy6k 2rtDOrs,Zyq 2ruDrrs,E1xg,Rrs,#rs 2rvDBrs,H1jk,!rs,#1jk 2rwDors 2rxDp1xg,q1xg,yrs,Vrs,(3uw,*rs 2ryDI334 2rzDsrs,Ddw,Ndw,!rs,%rs 2s0Dqrs,Brs,Qrs,%3uw 2s1Dors,q71h,t71h,w71h,z71h,C71h,F7t9,I71h,L71h,N8jn,O8jn,R8jn,S1jk,V8jn,Xh3a,Y8jn,#h3a 2s2DI1jk 2s3Dz1jk 2s4DC1xg,O1xg,Vrs,!1xg 2s5Do9n8,Abko,Mbko,Ybko 2s6Dz2jo 2s7DP1jk 2s8DW2d3 2s9Doyq,tyq,wyq,zyq,Dyq,Gyq,Jyq,Myq,Pyq,Syq,Vyq,Yyq,#yq 2saDp7ps,q7ps 2sbD#2bc,)2bc 2scDpyq,tyq,wyq,zyq,Ayq,Dyq,Gyq,Jyq,Myq,P1xg,Syq,Tyq,Vyq,Xyq,Y1xg,#1xg,&yq 2sdDsrs,R1jk,U7ps,Y3uw,$rs,*rs 2seDq1jk,w3h,C1jk,I3h,O1jk,!rs,#rs 2sfDyrs,zrs 2sgDArs,M15o 2shDz1xg,C1xg,I1xg,O3uw,R3uw,X3uw,Y3uw,%3uw,)3uw 2siD%15o 2sjDN3uw,P3uw,$3uw,)dw 2skDVrs 2slDP7ps,U3uw,Zbko 2smDBrs,Nrs,Y15o,Zrs 2snDGrs 2soDp91,q91,r91,s91,t91,u91,v91,w91,x91,y91,z91,A91 2spDobl,pbl,qbl,rbl,sbl,tbl,un6,vbl,wbl,xbl,ybl,zbl,Abl,Bbl,Cbl,Dbl,Ebl,Fbl,Gbl,Hbl,Ibl,Jbl,Kbl,Lbl,Mbl,Nbl,Obl,Pbl,Qbl,Rbl,Sn6,Tn6,Un6,Vn6,Wn6,Xn6,Yn6,Zn6,!bl,#bl,$bl,%bl,&bl,(bl,)bl 2sqDp3uw,B3uw,M3uw 2srDN7g,Oex,P7g,Z7g,!ex,#7g 2ssDq1jk,G1jk,Nrs,V1ab,!rs 2stDR3uw,#3uw 2suDt7ps,B3uw,Q3uw,!3uw 2svDRdw 2swDyyq,Byq,Eyq,Hyq,Kyq 2sxDz3uw,B3uw,X3uw 2syDr5k,s5k,t5k,u5k,v5k,w5k,x5k,y5k,z5k,D5k,E5k,F5k,G5k,H5k,I5k,J2s,K5k,L5k,P5k,Q5k,R5k,S5k,T5k,U5k,V5k,W5k,X5k,#5k,$5k,%5k,&5k,(5k,)5k 2szDC1xg,Frs,P1jk,Srs,Tyq,Y1xg,%rs,)dw 2t0Dq1xg,t1xg,y1xg,F1xg,O3uw,)3uw 2t1Dt7ps,O3uw,)3uw 2t2Dq3uw,y3uw,F7ps,O7ps 2t3Dq1xg,y1xg,F3uw,O3uw 2t4DEi,F3ud,J3ay,Paq,Q1p,R4q,Saq,%254 2t5DKbu 2t6Dv1xg,B3uw,I1xg,N3uw,Z3uw 2t7HA1i6ki,Gdpuo,Ma0vi,S5wsk,Yqx0o,&6b3o 2t8HM10j6,Su86,Y1iei,&weo 2t9HAs5w 2taHo1ddu,u1b2e 2tbHS14ic 2tcQop2f,rp2f,up2f,xp2f,Arci,Drcf,Grcf,Jrcf,M1gex,P1gex,Sp2f,Vp2f,Yp2f,#p2f,&p2f 2tdQouv6,ruv6,uuv6,xuv6,Auv6,Duv3,Guv3,Juv3,M16fr,P16fr,S16fr,V16fr,Y16fr,#16fr,&16fr 2teQDcux,G9n8,Jdi3,Mdi3,Pdi3,Sasx,Vasx,Yasx,#asx,&asx 2tfQx506,A506,D506,Gbfv,Jbfu,M5u9,P6o9,S406,V6o9,Ya0f,#8kx,&506 2tgQo3ux,r3ux,u3ux,x3h0,A3h0,D3h0,G35o,J35o,M35o,P35m,S35l,V30o,Y30o,#30o,&2w6 2thQo7pr,r99c,u99c,xbko,Abko,Dbko,Gbko,Jbko,Me59,Pe59,Se59,Ve59,Ye59,#cv0,&cv0 2tiQJ46i,M7gr,P3zc,S3zc,V3zc,Y3zc,#7nl 2tjQo9sl,r9sl,u9sl,xc8r,Ac8r,Did6,Gid3,Jid3,Mid3,Pid3,S7ci 2tkQocv0,rcv0,u7pr,x9n9,A7pr,D7pr,G9n9,Jcux 2tlQo2kl,r556,u7pu,x7pu,A556,D556,G556,J556,M556,P7pu,S7pu,V7pr,Y7pr,#7pr,&7pr 2tmQxbko,Abko,Dffl,Gffl,Jr06,Mi06,Pffj 2tnQo97i,r97i,u97i,x97i,Ak9c,D7w6,G7w6,J7w6,M7w6,P97i,S97i,V5x3,Y2yj 2toQo1aao,r1aao,u1aao,x1aao,A1aao,D1aao,G1aao,J1aao,Mjai,Pjai,Sjag,Vjaf,Yjaf,#jaf,&jaf 2tpQMcci,Pcci,Sccg,Vccf,Yccf,#ccf,&ccf 2tqQoaaf,raaf,uaaf,xaaf,Aaaf,Daae,Gaac,Jccf,Mccf,Pccf,Sccf,Vccf,Yccf,#ccf,&ccf 2trQPbko 2tsQop2f,rp2f,up2f,xp2f,Arci,Drcf,Grcf,Jrcf,M1gex,P1gex,Sp2f,Vp2f,Yp2f,#p2f,&p2f 2ttQoaaf,raaf,uaaf,xaaf,Aaaf,Daae,Gaac,Jccf,Mccf,Pccf,Sccf,Vccf,Yccf,#ccf,&ccf 2tuQMcuy,P9n9,Scux,V9n9,Y9n9,#9n9,&cux 2tvQo4ac,r4ac,u4ac,x4to,A4to,D4to,G4tn,J4tl,M4tl,P4tl,S4tl,V4tl,Y4tl,#4tl,&4tl 2twQP7pr,Saaf,V8ti,Yccf,#ccf,&aad 2txQo7pu,r7pu,u7pu,x7pt,A7pr,D7pr,G7pr,J9n9,M9n9,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr 2tyQo7pu,r7pt,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,M99c,P99c,S99c,V99c,Yffl,#ffl,&ffl 2tzQo7pr,r99c,u99c,xbko,Abko,Dbko,Gbko,Jbko,Me59,Pe59,Se59,Ve59,Ye59,#cv0,&cv0 2u0Qo9n9,r9n9,u9n9,x9n9,A9n9,D9n9,G9n9,J9n9,M9n9,Pcuy,Scux,Vcux,Ycux,#cux,&cux 2u1Qo8ti,r8ti,u8ti,xaaf,Aaaf,Daaf,Gaaf,Jaac,Maac,Paac,Saac,Vaac,Yaac,#aac,&aac 2u2QY336,#333,&333 2u3Qo8ti,r8ti,u8ti,xaaf,Aaaf,Daaf,Gaaf,Jaac,Maac,Paac,Saac,Vaac,Yaac,#aac,&aac 2u4Qo8r9,r8r9,u8r9,x8r9,A8r9,D8r9,G8r8,J8r9,Mddl,Pddl,Sddl,Vddl,Yddl,#c5u,&c5u 2u5Qo3ux,r3ux,u3ux,x3h0,A3h0,D3h0,G35o,J35o,M35o,P35m,S35l,V30o,Y30o,#30o,&2w6 2u6QD7eo,Gbul,Jbul,M85c,Pb40,Sb40,Vb40,Yb3x,#7eo,&jr0 2u7Qo5sc,r6m3,u5sc,x559,A558,D556,G556,J5sc,M6m3,P5sc,S5sc,V5sc,Y6m3,#6m3,&6m3 2u8Qokfc,rkfc,ukfc,xkf9,Akf9,Ddm6 2u9Qr5if,u5if,x5if,A5if,D5if,G5if,J5if,M5if,P6fg,S5if,V5if,Y5if 2uaQol1l,rs23,u70l,xs23,Al1l,Ds23,Ps23,Sl1l,Vs23,Yl1l 2ubQo5if,r5if,u5if,x5if,A5if,D5if,G5if,J5if,M5if,P5if,S5if,Vcv0,Ycuz,#cux,&cux 2ucQo5if,r5if,u5if,x5if,A5if,D5if,G5if,J5if,M5if,P5if,S5id 2udQx6fi,A6fi,D6fi,G7pr,J7pr 2ueQA5if,D5if,G5if,J5if,M5if,P5if,S5if,Vcv0,Ycv0,#cux,&cux 2ufQo8g8f,r8cxc,u8cxc,x7ull,A8yz0,D8scx,G848u,J8a16,M8669,P7qqr,S7rzc,V94hf,Y8wrl,#9cxn,&9n80 2ugQMdw0,Pdw0,Sdw0,Vn5c,Yn5c,#hd0,&hd0 2uhQo360,r480,u480,x480,A360,D3sr,G3sr,J8v6,M6c0,Pbec,S6bz,Ve8x,Y8jr,#6yr,&2j6 2uiQu7pt,x6m3,G8oi,Sbko,V9x6,Y8oi,#8oi,&7pr 2ujQr5sc,u6m3,x5sc,A5sc,P7pt,S4mo,V7pr,&5sc 2ukQojaf,rjaf,ujaf,x12kx,A12kx,Dcv0,Gcux,J12kx 2ulQoffl,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mffl,Pffl,Sffl,Vffl,Yffj,#ffi,&ffi 2umQu6m3,x5sc,A6m3,D5sc,G5sc,J6m3,M7pu,P7pu,S7pt,V7pr,Y7pr,#7pr,&7pr 2unQu7pr,x7pr,A7pr,D7pr,G7pr,J9n9,Mcv0,Pcv0,Scv0,Vcuy,Ycux,#9n9,&9n9 2uoQon5c,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mn5c,Pn5c,Sn5c,Vn5c,Yn5c,#n5c,&n5c 2upQon5c,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mn5c,Pn5c,Sn5c,Vn5c,Yn5c,#n5c,&n5c 2uqQo6y0,r6y0,u6y0,x7pt,A5sc,D6m3,G6m3 2urQo7pu,r8oi,u7ps,x7pr,A7pr,D99c 2usQo4mo,r3ux,u47i,x47i,A47i,D47i,Gbko,Jbko,Mbko,Pbko,Sbko,Vbko,Yffl,#ffl,&ffj 2utQo2qi,r2bc,u2i9,x2i9,A3cf,D3cf,G3i9,J7pr,M99c,P99c,S99c,V99c,Yffl,#ccg,&ccf 2uuQo92r,r92r,u92r,x92r,A92r,D92r,G30x,Mdm3,Pdm3,Sdm3,Vdm3,Ydm3,#dm3,&dm3 2uvQoeb6,reb6,ueb6,xeb6,Aeb6,Dmw9,Gbg6,Jbg3,Mbg3,Pbg3,S8l3,V8l3 2uwQo5sc,r5sc,u5sc,x7pr,A99c,D99c,G99c,Jbko,Mffl,Pffk,Sbko,Vbko,Ybko,#bko,&bko 2uxQo9n9,r9n9,u9n9,x9n9,A9n9,D9n9,G9n9,J9n9,M9n9,Pcuy,Scux,Vcux,Ycux,#cux,&cux 2uyQob16,rb16,ub14,xb13,A7cr,D7cr,G7cr,J7cr,M5il,P5il,S5il,V5il,Yb13,#5il,&5il 2uzQxaaf,A7pt,D7pr,G7pr,J6m3,Mbko,P99c,S99c,V99c,Ybko,#bko,&bko 2v0Qo6d6,r6d6,u6d6,x6d3,A41u,D41u,G4gf,J1hf 2v1QP556,S556,V556,Y336,#335,&333 2v2Qo7er,r333,u88c,x669,A669,D669,G5ai,J5ai,M7er,P7er,S7er,V99f,Y99f,#7er,&7ep 2v3QMffk 2v4Qollu,rllt,ullr,xllr,An5c,Dllr 2v5Qo4i9,r35l,u35l,x35l,A35l,D2v9,G2v9,J8lo 2v6Qoppx,rppx,uppx,xppx,Auv6,Duv6,Guv6,Juv3,Muv3,Puv3,Suv3,Vppx,Yppx,#ppx,&n5c 2v7QY7pu,#556,&7pr 2v8Qoccf,rccf,uccf,xccf,Affl,Dccf,Gccf,Jffl,Mffl,Pffl,Sffl,Vffl,Yaaf,#aad,&ccf 2v9Qobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x 2vaQA4to,D4tn,G4tl,J4tl,M4tl,P4tl,S5if,V5if,Y5if,#5if,&5if 2vbQokkr,rffl,uffl,xffl,Affl,Dffi,Gbko,Jbko,Mbko,P99c,S99c,V99c,Y99c,#7pr,&7pr 2vcQP7pr,Saaf,V8ti,Yccf,#ccf,&aad 2vdQocci,rccg,uccf,xccf,Accf,Dccf,Gccf,Jffl,Mffl,Pffl 2veQu9x5 2vfQon5c,r1jl,u4mo,x4mo,A4mo,D3ux,G3ux,J3uu,M4mo,P4mo,S4mo,V4mo,Y3b0,#5if,&5if 2vgQo6fi,r5if,u5if,x5if,A5if,D5if,G5if,J5if,M5if,P6fi,S5if,V5if,Y5if,#6fg,&6ff 2vhQubko,xbko,Abko,Dbko,Gbko,Jbko,Mbko,Pbko,Sbko,Vbko,Ybko,#bko,&bko 2viQMffl,Pffl,Sffl,Vffl,Yffk,#ffi,&ffi 2vjQobtc,r5wo,u5wo,x5bf,A5bf,D5bf,G4u0,J4u0,M380,P380,S3jl,V3e3,Y3e0,#3e0,&38x 2vkQo3ux,r3ux,u3ux,x3h0,A3h0,D3h0,G35o,J35o,M35o,P35m,S35l,V30o,Y30o,#30o,&2w6 2vlQoed9,red9,ued9,xed9,Aed9,Ded9,Ged9,Jed9,Med6,P9ku 2vmQo6u0,r6tz,u5uu,x5uu,A3f0,D3so,G3so,J93x,Mdnx,P6tx,S6tx,V6tx,Y6tx,#6tx,&62o 2vnQo7pu,r7pu,u7pu,x7pt,A7pr,D7pr,G7pr,J9n9,M9n9,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr 2voQo7pu,r7pt,u7pr,x7pr,A7pr,D7pr,G7pr,J7pr,M99c,P99c,S99c,V99c,Yffl,#ffl,&ffl 2vpQo6r3,r6r3,u6r3,x6r3,A6r1,D6r0,G6r0,J6r3 2vqQon5c,rn5c,un5c,xn5c,An5c,Dn5c,Gn5c,Jn5c,Mffl,Pffl,Sffl,Vffl,Yffk,#ffi,&ffi 2vrQoffl,rffl,uffl,xffl,Affl,Dffl,Gffl,Jffl,Mffl,Pffj,Sffi,Vffi,Yffi,#bko,&ffi 2vsQoaaf,r558,u556,x556,A556,D556,G556,J556,M556,Paaf,S556,V556,Y556,#3ux,&3ux 2vtQJbko,Mdi3,Phd0,Shd0,Vhd0,Ydw0,#dw0,&ffl 2vuQo5sc,r5sc,u5sc,x7pr,A99c,D99c,G99c,Jbko,Mffl,Pffk,Sbko,Vbko,Ybko,#bko,&bko 2vvQo9n9,r9n9,u9n9,x9n9,A9n9,D9n9,G9n9,J9n9,M9n9,Pcuy,Scux,Vcux,Ycux,#cux,&cux 2vwQo7pu,r8oi,u7pu,x7pu,A7pr,D99c,Gbko,Jbko,Mdi3,Pdi3,Sdi3,Vdi3,Ydi3 2vxQu5sc,x5sc,A5sc,D5sc,G7pr,J8oi,M9x6,P9x6,S8oi,V9x6,Y9x6,#9x5,&9x3 2vyQx7pu,A7pu,D7ps,G7pr,J7pr,M7pr,P7pr,Sn5c,Vn5c 2vzQo9x6,r6y0,u6y0,x6y0,A7pt,D7pr,M4qx,P5m0,S669 2w0Qo48u,r48u,u48u,x48u,A48u,D90u,Gdsr,J48u,M48u,P4rz,S48u,V4rx,Y4rx,#5gi,&5gi 2w1Qo4mo,r4mo,u4mo,x559,A559,D556,G556,J556,M556,P556,S556,V5sc,Y5sc,#6m3,&6m3 2w2Qrcci,uccg,xaaf,A7pr,D7pr,G7pr,J6m3,Mbko,P99c,S99c,V99c,Ybko,#bko,&bko 2w3Qo8oi,r8oi,u8oi,x8oi,A8oi,D8oi,G8oi,J8oi,M9x6,P8oi,S9x6,V9x6,Ycuy,#d86,&d86 2w4Qu74m,x74l,A5pc,D5pc,G5pc,J5pc,M5pc,P5pc,Sh3x 2w5QPffl,Skkr,Vkkr,Yffk,#ffi,&kkr 2w6Q&12kw 2w7Qozkf,rzkf,uzkf,xhs6,Ahs6,Dzkf,Gzkf,Jzke,Mzkc,Pzkc,Szkc,Vzkc,Ylc9,#lc9,&lc9 2w8QJuv6,Muv6,Puv5,Suv3,Vuv3,Yuv3,#uv3,&uv3 2w9Qun5c,xffl,Affl,Dffl,Gn5c,Jn5c,Mffl,Pffl,Sbko,Vffj,Yffi,#ffi 2waQo20ao,r4kx,u3yx,x493,A4kx,D4yl,G4yl,Jatp,M5yc,P5eu,S5eu,V5yc,Y5yc,#5yc,&7fx 2wbQGhiq,Jqyc,Mmgl,Pj3c,Sell,Vell 2wcQo7pr,r7pr,uffl,xffl,Affl,Dffl,G7pr,J7pr,Mffk 2wdQoffl,rffl,uffk,xffi,Affi,Di06,Gi06,Ji06,Mi06,Pi06,Si06,Vi06,Ydi3,#di3,&di3 2weQocv0,rjaf,ujaf,xjaf,Ajaf,Dcv0,Gcv0,Jcv0,Mcv0,Pcv0,Scv0,Vcuy,Ycux,#cux,&cux 2wfQoebx,rebx,ugpu,xgpu,Agpu,Dgpu,Ggpu,Jgpu,Mgpu,Pgpu,Sk29,Vebx,Yebw,#ebu 2wgQM4qx,P5m0,S669,V7pu,Y4tl 2whQM903,Pffl,Sffl,Vccf,Yffl,#ffk,&ffi 2wiQo7pu,r6m3,u7pu,x7pu,A7pt,D7pr,G7pr,J7pr,M7pr,P6m3,S6m3,V6m3,Y6m3,#6m3,&6m3 2wjQo6b9,r6b9,u6b9,x6b9,A6b9,D6b9,G6b9,J6y0,M6y0,P7pu,S5sc,V4r0,Y4r0,#4qy,&4qx 2wkQojai,rjai,ujai,xjag,Ajaf,Djaf,Gjaf,Jjaf,Mjaf,Pjaf,Sjaf,Vjaf,Yjaf,#cv0,&cv0 2wlQu7pr,x7pr,A7pr,D7pr,G8ti,Jaaf,Mccf,Pccf,Sccf,Vaae,Y8ti,#8ti 2wmQo6ux,r6ux,u6ux,x6ux,A6ux,D7pu,G7pu,J7pu,M7pr,P7pr,S7pr,V7pr,Y7pr,#7pr,&7pr 2wnQouv6,ruv6,uuv6,xuv6,Auv4,Duv3,Guv3,Juv3,Muv3,Puv3,Sn5c,Vn5c,Yuv3,#uv3,&uv3 2woQoffl,rffl,uffl,xffj,Affi,Di06,Gi06,Ji06,Mffi,Paac,S9x6,V9x6 2wpQuaaf,xaad,Accf,Dccf,Gccf,Jaac,Mi06,Pffl,Scv0,Vaac,Yffl 2wqQobhu,r5qx,u5qx,x569,A569,D569,G4pc,J4pc,M34u,P34u 2wrQo5e0,r5e0,u5e0,x5e0,Ackr,D6qi,G6qi,J6qi,M76r,P76r,S76r,V76r,Y76r,#76p,&76o 2wsQD8oi,G8oi,J8oi,M8oi,P8oi,S8oi,V8oi,Y8oi 2wtQMn5c,Pyq0,Syq0,Vyq0,Yyq0,#yq0,&yq0 2wuQPcuy,S9n9,V7pr,Y5if,#5if,&6fi 2wvQo9x6,D7pu,J7pt,M4qx,P5m0,V7pr,Y4tl,#bko,&n5c 2wwQo97f,ra89,u7o6,x7o6,A650,D650,G650,J650,M64x,P64x,Siex 2wxQS3,V3,Y1 2wyQS3,V2 2wzQo3,r3,u3,x3,A3,D3,G1 2x0QM3,P3,S1 2x1Q#3 2x2QS3,V3,Y1 2x3Q#5,&3 2ygQo3,r3,u3,x3,A3,M6,P6,S6,V6,Y6,#9,&9 2yhQo3,r3,u3,x3,A3,D6,G3,J3,M3,P3,S3,V3,Y6 2yiQo6,r9,u6,x9,A6,D9,G9,J6,M6,P6,S6,V3,Y3,#3,&3 2yjQo3,r3,u3,x3,A3,D3,G3,J1,M3,P3,&3 2ykQo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,S3,V3,Y3,#3,&3 2ylQo3,r3,u3,x3,A3 2ymQu3,x3,G1 2ynQr3,u3,x3,D3,G3,J3,M3,P3,S3,V3,Y3,#3,&3 2yoQo1,x3,A3,D3,G3,M3,P3,S3 2ypQM3,P3,S3,V6,Y6,#6,&6 2yqQo3,r3,D3 2yrQP3,S1 2ysQo3,r3,u3,x6,A3,G3,J3,P3,S3,V3,Y3,#3,&3 2ytQo3,r3,u3,x6,A6,D6,G6,J6,M6,P9,S9,V6,Y6,#7,&9 2yuQo3,r3,u3,x3,A3,D3,Gc,J9,M3,P3,S3 2yvQP3,S3,V3,Y3 2ywQo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,S3 2yxQo3,r3,A3,D3 2yyQo3,r3,u3,G3,J3 2yzQo3,r3,u3,x3,A3,D2,J3,V3,Y3,&3 2z0Qo3,r3,u3,x3,A3,D3,G3,J3,M3,P3 2z1Qo3,r3,u3,x6,A6,D5,G3,J3,M3,P3,S3,V3,Y3,#3,&3 2z2QD3,V3,#3,&1 2z3Qo6,r6,u6,x6,A6,D6,G6,J6,M6,P6,S3,V3,Y3,#3,&3 2z4Qr3,u3,x3,A3,D3,G3,J3,M3,P3,S2 2z5Qo3,r3,u3,A3,D3,G2,M3,P3,S6,V6,Y6,#6,&6 2z6Qo6,r6,u9,x8,A6,D6,G6,J6,M9,P9,S9,V9,Y9,#c,&c 2z7Qo3,r3,u3,x3,A3 2z8Qo6,r6,u3,x9,A3,D3,G3,J9,M3,P3,S9,V3,Y3,#3,&9 2z9Qo3,r3,u1,x3 2zaQo6,r3,u3,x3,A3,D3,G3,J6,M3,P3,S3,V3,Y3,#3,&3 2zbQo3,r3,u3,x3,A3,D3,G3,J3,M3,P3,S1 2zcQo3,r3,u3,x3,A3,D3,G3 2zdQo3,r3,u3,x3,A3,D2,G3,P3,S3,V3,Y3,#6,&3 2zeQo3,r3,u2,&3 2zfQo3,r3,u3,x1,V3,Y3 2zgQo3,r3,u1,P3,S3,V3,Y3,#3,&6 2zhQo6,r3,u3,V3,Y3,#3,&3 2ziQo3,r3,u3,x3,A3 329~3- 32a~u- 32b~P- 32c~B- 32d~0- 32e~W- 32f~00 32g~0- 32hDo1,s1,x1,E1,J1,$1 32iDo1,s1,E1,J1,V1 32jDo1,s1,E1,J1,Q1 32kDs1,L1,Q1 32lDw1,T1,Z1,(1 32mDo1,u1,A1,G1,N1,S1,Y1,&1 32nDu1,z1,E1,N1,%1 32oDo1,u1,A1,G1,&1 32pDo1,u1,A1,M1,S1 32qDo1,u1,A1,S1,&1 32rDo1,u1,A1,G1,M1,R1 32sDo1,u1,A1,G1,M1,R1 32tDo1,u1,A1,G1,M1,R1 32uDC1,H1 32vDv1,B1,H1,Z1 32wDB1,H1,N1,U1 32xDs1,y1,E1,K1,Q1,X1 32yDs1,y1,E1,K1,Q1,X1 32zDD1,P1,V1,$1 330DD1,J1,P1,V1 331Dq1,x1,I1,U1,!1 332Dq1,x1,U1,!1,)1 333Ds1,E1,Q1,W1 334DV1xg 335DR3uw 336DUrs 337Do6y,qdw,sdw,y1jk,Frs,N2jo,!2p8 338DXdw 339DMdw 33aDCsx,Irs,Vdw,W5eg 33bDk6y,trs,wrs,Frs,Jrs,R3uw 33cDWdw 33dDVdw 33eDU6y 33fDZ1sxgn,!16wlu,$20pb6,%290ld 33gDAwc4e,Bwc4p,D69t 33hDA10wc,Bzq7t,C2eh3,Dc4e8 33iDGlnfi,&11rop 33jDZxiye,#3167,$2u2o7 33kDE8qby,F11o8c,Gohrh,H11e8,&ep16 33lDD1yjqy,Ejuxs 33mDE1xzyy,Fud46 33nD)erdq,*8nvo 33oDGqrfv 33pDA460,B5z2u,C80g,J44rf,Z8ssw,!ibb,$1t6l 33qDH275q,Isnd,J3uue 33rDGbglh,H3gwh,J4jh5 33sDJ5qu9,)8etz,*s450 33tDB2qx6h 33uDIbwgr,Jdzvu,K40f 33vDIkeqf,Jxdc3 33wDI9j15,J14ykr,K9vl 33xDJ1czah 33yDIudok,Jvgle 33zDId4r4,J19u93 340D)gup8,*bhys 341DJd77r,)ee1v,*74u7 342DIci34,Jwmh3 343Driy8,s11k,t6fwo,vflx,w7iah,yo2sh,z64fr 344DJmo7y 345DJ1tv2n,)14vk2,*45a5w 346DI68z,J414kh,)bx7o,*49l6d 347DItblh,J3rzxt,)1atys,*6svt6 348DMrs 349Dp6y,t1xg,D1xg,$1xg 34aDtdw 34bDtdw 34cD$3uw 34dDOrs 34eDO6y,!6y,%6y 34fDRdw 34gDz3uw,B3uw,X3uw 34hDI6y,Kku,Ors,Ydw 34iDtdw 34jD%255s 34kDt16v7k,C16v7k,P5cwg,Xlfls,)lfls 34lDClfls,Ilfls,Plfls,S4abk,Ujag,!lfls 34mDLlfls 34nDQ7ps 34oDQapsw,Uapsw,%5cwg,)apsw 34pDJ255s 34qDJn5c 34rDv5cwg,wg2pc,Blyw8,D4tm0,Foncg,G1lhve,Hqd2l,Iqsi8,J1h85k,T37qo,Wcuyo,X6p4k,!kwbc,$12kw,%mi6o,&g2pc,(a6ig,)de94 34sCo6kr20,M2ywdv 34tTA5xh7,B5xh7,C5xh7,D5xh7,E5xh7,F5xh7,G5xh7,H5xh7,I5xh6,J5xh6,K5xh6,L5xh6 34uDq6n74,D7ps0,O7ps0,!7ps0 34vDq5cwg,s7ps,x7ps,B5cwg,J3uw,O5cwg,#5cwg 34wDq63wo,B5cwg,Dr08,R5cwg,Vr08,Y12kw,!5cwg 34xDo5cwg,D5cwg,T5cwg,!2og8 34yDs5sc,w12kw,z12kw,A5cwg,K5cwg,P12kw,V5cwg 34zDy48s,z6fhc,C7ps,L5cwg,V5cwg 350Ds5cwg,w12kw,x12kw,yapsw,Cjag,Ejag,Fjag,J255s,K255s,Q63wo,Sjag,U255s,!5cwg,#7ps,$12kw,(16fs,)3fgg 351Dx5etw,C5cwg,K5cwg,Q5cwg,Rjag,Tjag,W5cwg,!5cwg,#5cwg,$jag,)16fs 36jDw1 36kDY1 36lDp1 36mDO1 36nDu1 36oDN1 36p~tD 36q~NN 36r~BN 36s~NW 36t~AA 36u~tt 36v~yy 36w~tt 36x~qE 36y~PP 36z~ZZ 370~)) 371~F% 372~kP 373~F! 374~sI 375~pp 376~pN 377~pR 378~pp 379~ww 37a~zz 37b~!! 37c~## 37eDx1,z2 37fDz2,H2,T2,X1 37hDt1,x1,B1,C1,E1,G2,H1,I1,J2,K2,!1,#1,)1,*2 37iDE1,!1,)1,*1 37jDI1 37kD+1 37lDp1,C1,D1,$1 37mDQ1 37nDA1,F1,H1,M1,)1 37oDp1,D2,R1,U1,$1 37pD!1,%1 37qDo2,p1,q3,v1,B1,C1,D1,L1,U2,(2 37rDp1,q3,B3 37sDp1,q1 37tDw1,A1,K1 37uDq1,r1,v1,x1 37vDo1 37wD$1 37zDo3,p2,q5,r3,t1,v1,w1,x4,y3,z1,A1,B1,C3,D2,E3,G1,I3,J1,K1,L1,Q1,S1,U1,Y3,Z1,%1,(1 380DB1,C1,$1 381Dr1 382Dq1,B1,U1 383Dq1,B1,C1 384DM1 385D$1 386DC1 387DS1 388DR1 389D)1 38aDC1 38bDx1,I1 38cDv1 38dDG1 38eDM1,R4 38f~rt 38g~AA 38h~EH 38i~uu 38j~qH 38k~pz 38l~qq 38m~EE 38n~yy 38o~pG 38p~pE 38q~FF 38r~EE 38s~ww 38t~su 38u~GG 394Do5,q5,s5,t5,u9,w4,x4 395De2,j2,q2 396DL1 397DU1 398Ds2 399Dw1,J3 39aDy1,I1 39bDS2 39cDp1,u1,K2,P1,X3 39dD!2 39eDM2,N1,O1,P5,Q1 39fDN1,P1,Q1 39gDp3,w4 39hDN1 39iD&1 39jDq1,t1,w1 39kDD1 39lDo1,p1,q2,r2 39mDq1,W1,!2,&1 39nDq1,W1,&1 39oDM1,N1,P1,X3 39pDM3,T2,W1,X1 39qDJ1,R1,U1 39rDJ1,U1 39sDR1,%1 39tDO1 39uDv2 39vDU1,Y1,$1 39wDL1,O2,P2,W1 39xDy1,O2,P1,W1,Y1 39yDj1,o2 39zDY2,$2,%1,(1 3a0Dt2 3a1Do2,p1,r1 3a2DM1 3a3D!2 3a4D!1 3a5DR1,S5,T3,U2,Y1,Z1 3a6DS1,T2,Z1 3a7DN1,O1,P1,Q2 3a8DO3,P1,Q1 3a9Dt3 3aaD%1 3abDV1 3bpDD2 3bqDr1 3brDq1,t1,v1,C1,D1,S1,Z1,&1,*1 3bsDp1,t1,v1,B1,D2,E1,F1,H2,N1,*1 3btDr1,t1,v1,w1,B2,H2,N1,Z1,#2,(1,*1 3buDt2,w1,B2,H1,I1,J1,N1,P1,T1,#2,*1 3bvDy2,D1,J1,S1,)1 3bwDH1,J1,Z2 3bxDq1,E1,Q1,S1 3byDE1,!2,)1 3bzDv1,T2 3c0DP1,%3 3c1DE1,P1,*1 3c2DE2 3c3DE1,%1 3c4DP1,*2 3c5D#1 3c6DD1 3c7DP1 3c8Dr1,P1 3c9DP1 3caDQ2 3cbDQ1 3ccDQ1 3cdDQ1 3ceDQ1 3cfYoc,A4 3cgYMc 3chYo9 3ciYob 3cjYA9 3ckYAa 3clYo9 3cmYo9 3cnYoc 3coYob 3cpYMc 3cqD+1";
const BUB: Record<string, number[]> = { D: [240, 350, 197, 276], R: [760, 350, 200, 280], X: [500, 350, 55, 300] };
const IXE0 = "8m.tt.0.5za 96.vd.0.668 9b.uy.0.asw 9e.q8.0.avo 9f.v9.0.5eg 9z.tq.0.ga4 a0.tg.0.25s a2.ul.0.2bc a5.w7.0.334 aa.qc.0.dbg ac.qw.0.3uw ag.r6.0.anc ai.r6.0.1xg ao.qm.0.1jk aq.uh.0.2bc aw.q8.0.5eg b1.ua.0.50k b6.rj.0.3h0 b8.ry.0.7k8 bh.ro.0.6y0 bj.sx.0.3ny bu.v2.0.668 by.qa.0.5le bz.qz.0.334 bz.ua.0.334 c1.q9.0.2bc c1.rx.0.2bc c5.sx.0.3uw c6.re.0.2bc c8.we.0.2p8 cc.th.0.99c ci.qd.0.50k cs.qx.0.5za cz.qu.0.3uw d3.sw.0.281 d8.sd.0.53c db.th.0.3uw dc.tj.0.1xg dl.rz.0.24e dl.vn.0.334 do.v2.0.2bc dx.q8.0.334 dx.ry.0.1st dy.tg.0.1jk e1.ts.0.2p8 e2.r5.0.24e ec.sn.0.4mo wp.a.0.668 wp.2g.0.go0 wp.5i.0.9n8 wq.5.0.6k4 wq.12.0.58w wq.36.0.668 wr.0.0.8hk wr.z.0.7ps wr.42.0.690 ws.5.0.2p8 ws.14.0.1xg ws.21.0.2p8 wt.k.0.334 wt.l.0.50k wt.70.0.3h0 wu.a.0.1jk wu.6j.0.2p8 wv.1k.0.3uw wv.1l.0.hlc wv.4j.0.bko ww.1m.0.fic ww.3o.0.8hk ww.uk.0.8wl wx.c.0.2bc wy.11.0.8oi wy.22.0.956 wy.s2.0.a4l wz.3h.0.9q0 wz.84.0.334 wz.vh.0.58w x0.12.0.2bc x1.m.0.b40 x1.1d.0.57i x1.3n.0.4mo x2.22.0.1jk x2.58.0.3uw x2.r6.0.3h0 x3.1w.0.dw0 x3.2e.0.hlc x3.3l.0.hd0 x4.q8.0.2w6 x4.rb.0.38o x5.3t.0.3uw x5.qz.0.4mo x5.rc.0.3h0 x6.5q.0.1yf x6.tq.0.5sc x6.uw.0.2bc x7.22.0.8vg x7.4j.0.99c x7.5g.0.7y4 x8.0.0.50k x8.d.0.1xg x8.18.0.3uw x9.a.0.8hk x9.22.0.334 x9.32.0.5sc xa.11.0.334 xa.1w.0.3bg xa.3r.0.aly xc.r.0.5eg xc.3l.0.2p8 xd.31.0.dkw xd.53.0.5t5 xd.qx.0.4v0 xe.1l.0.1jk xe.5q.0.1jk xe.r5.0.1xg xf.e.0.48s xf.12.0.6ek xf.5w.0.48s xg.3b.0.2p8 xg.4h.0.668 xg.5n.0.2bc xh.h.0.bf4 xh.12.0.o2t xh.3c.0.7ps xi.2f.0.58w xi.2n.0.334 xi.3n.0.3h0 xj.e.0.2p8 xj.12.0.6k4 xj.40.0.3uw xk.1y.0.3h0 xk.25.0.3h0 xk.3t.0.4pu xl.i.0.93s xl.2l.0.4tm xl.43.0.60o xm.2.0.668 xm.3.0.8vg xm.3d.0.6y0 xn.l.0.fl4 xn.16.0.7sk xn.4n.0.6y0 xp.31.0.a6o xp.53.0.bt0 xp.r3.0.8kc xq.i.0.1jk xq.18.0.2bc xq.42.0.3h0 xr.46.0.4h4 xr.4h.0.5eg xr.uy.0.50k xs.45.0.1xg xt.2m.0.6y0 xt.3c.0.6y0 xt.59.0.7bw xu.0.0.1jk xu.16.0.5ms xu.1f.0.2bc xv.l.0.g7c xv.16.0.e9w xv.1f.0.p2s xw.2w.0.2jo xw.3u.0.1xg xw.7u.0.6ek xx.r9.0.1xg xy.1l.0.668 xy.26.0.bko xy.6j.0.4tm xz.l.0.d1g xz.16.0.b6s xz.1f.0.ens y0.1e.0.1jk y0.24.0.1jk y1.c.0.1jk y1.2x.0.50k y1.tj.0.1jk y2.l.0.a14 y2.1g.0.7bw y2.29.0.3uw y3.1a.0.2qd y3.4i.0.24e y3.qm.0.1xg y4.u.0.1jk y4.1f.0.9n8 y5.2.0.1xg y6.3n.0.3ny y7.b.0.af0 y7.1f.0.3uw y7.2c.0.3h0 y8.1l.0.fnw y8.3k.0.ffk y8.4j.0.ffk y9.11.0.2p8 y9.2a.0.2p8 y9.qq.0.4mo ya.s.0.8c0 ya.u.0.7ps ya.16.0.ffk yb.3k.0.d48 yb.4j.0.bko yb.qh.0.5sc yc.3r.0.3mk yc.5m.0.2p8 yc.r6.0.2e4 yd.b.0.1jk yd.i.0.2p8 yd.z.0.1jk ye.15.0.ffk ye.4h.0.mrg ye.4p.0.di4 yf.k.0.1xg yf.5a.0.3uw yf.rl.0.7ps yg.6p.0.1xg yh.2g.0.564 yh.31.0.4vu yh.53.0.8d0 8n.vj.1.175 d7.vf.1.7a wq.4j.1.75 wt.k.1.jn wt.7e.1.fu x3.r.1.qg x3.2e.1.dm xv.1f.1.12w xz.1f.1.12w y4.1f.1.g7 ye.3h.1.z2 ye.rn.1.1ha wp.2g.2.3ix wr.0.2.1jy ws.5.2.1vl wv.4j.2.5jo ww.2a.2.3x5 wy.10.2.we x3.4h.2.8xr x6.4h.2.u6 x7.4j.2.3sv x9.a.2.38r xa.p.2.12e xc.r.2.385 xd.53.2.1oa xf.12.2.1ig xg.4h.2.3wr xh.12.2.4l1 xj.4.2.zu xk.25.2.1cy xm.2.2.16g xn.1f.2.22a xp.53.2.4uy xt.3.2.zb xv.1f.2.4kj xw.2w.2.1uc xz.1f.2.30u y4.1f.2.1rx y6.3n.2.wr y8.4j.2.7e7 ya.16.2.15i yb.4j.2.7e7 ye.4h.2.7fh yf.5a.2.1q6 yh.53.2.2mw wn.jz.3.6ek wo.k5.3.50k wp.jt.3.uv4 wq.jr.3.4c9 wr.jr.3.twe ws.jx.3.7ps wt.jx.3.7ps wu.js.3.6y0 wv.js.3.2bc ww.ju.3.50k wx.jt.3.1qi wy.k2.3.48s wz.j1.3.7wq x2.k5.3.3vc x3.js.3.3p3o x5.jt.3.1qi x6.jt.3.48s x7.jt.3.4mo x8.jr.3.rs x9.js.3.a14 xa.jv.3.334 xb.js.3.334 xc.js.3.668 xd.js.3.3sbn xe.jv.3.1jk xf.jw.3.1jk xg.jt.3.6k4 xh.jr.3.18d8 xi.jw.3.2jo xj.k8.3.1jk xk.k2.3.2d3 xl.jr.3.cje xn.ju.3.ffk xp.k4.3.4mo xq.jr.3.jag xr.js.3.ffk xs.k1.3.6d6 xt.jw.3.1jk xu.jr.3.1xg xv.jw.3.sxo xw.k4.3.15o xx.js.3.byk xy.js.3.rs xz.jw.3.n5c y0.jt.3.3h0 y1.jv.3.rs y2.jz.3.30c y4.jr.3.hdi y5.k5.3.bko y6.k1.3.1nm y8.jt.3.5wz ya.k3.3.7ps yb.jt.3.jag yc.j1.3.dw yd.jr.3.4tm ye.j1.3.bko yg.k1.3.50k yh.js.3.92e j1.ry.4.ffk j1.sl.4.ffk j2.qx.4.n5c j2.u8.4.bko jt.t4.4.a2s k0.ru.4.bu k5.qa.4.ffk q3.sp.6.3927k q4.qu.6.49ki q6.t4.6.s5w zx.tg.6.2og8 zx.tq.6.14ic 8l.zf.8.c7tc 8n.yp.8.f3zc 8s.yp.8.390z 8t.yv.8.2com 90.yu.8.1dq4 97.z2.8.50k0 99.zd.8.z86 9k.z7.8.4919 9t.yr.8.290o a2.zi.8.2n5x a3.zj.8.36gd";
const IXE1 = "ab.z1.8.37ym ac.zf.8.e1eg al.yu.8.2ef4 an.yu.8.4qs5 aq.z6.8.bko at.zf.8.c7tc b8.yu.8.4qs5 be.ys.8.255s bg.yv.8.1yqb bi.yt.8.1psv bn.yq.8.3blk bn.z2.8.4128 bo.z2.8.50k0 bs.yi.8.4jys bs.zf.8.45wu bz.yt.8.99c c1.zf.8.45wu c2.z2.8.4h9k ca.yu.8.1dq4 cc.yn.8.32ur ch.z8.8.2gd8 co.z1.8.37qo cp.yi.8.1v21 cr.yw.8.6fhc cw.zh.8.342e d1.zh.8.1omj d6.yq.8.yq0 d6.zh.8.2i0r db.z4.8.3jwlk do.z8.8.3eoo f3.ze.8.2jtk wn.i4.8.1xkz wn.yv.8.1dtn wp.gq.8.5jbx wp.i0.8.7xhs wq.hx.8.2j7q wq.zf.8.3ntd wr.g7.8.9n80 wr.ga.8.9n80 ws.fp.8.1bkb ws.hh.8.1csy wt.gd.8.3x2a wt.h9.8.2x4y wu.g6.8.48s0 wu.gr.8.4deo wv.fx.8.495w wv.yi.8.4jys ww.ft.8.39o4 wx.g0.8.364h wz.fy.8.13i3 x1.yt.8.oow x3.ge.8.2veg x4.yx.8.ffk x5.gm.8.3n68 x6.hp.8.vgr x7.i1.8.bn8l x8.g3.8.kkr x9.gf.8.5jl7 xb.fr.8.20ni xb.ge.8.1khq xc.hi.8.54xf xc.yt.8.1psv xd.hj.8.3ops xe.i1.8.9x5 xf.gr.8.2b03 xf.yi.8.2ecg xg.hx.8.46go xg.i0.8.300w xh.fr.8.20ni xh.yu.8.1dq4 xj.gl.8.3uw0 xk.gp.8.2re2 xl.yq.8.3blk xl.z2.8.4128 xm.fr.8.1i0g xm.z2.8.857k xn.ga.8.6bmg xn.hh.8.2cvk xo.ge.8.3cdc xp.fx.8.495w xp.yi.8.4jys xq.hh.8.3vgu xq.hn.8.2zqz xr.hh.8.2sb4 xs.fz.8.1qpw xt.gu.8.2a12 xt.h8.8.27uc xu.g0.8.3utd xv.hs.8.437a xx.hn.8.1tl4 xx.zj.8.300w xz.hd.8.12kw xz.zf.8.cn8w y0.yn.8.6uww y0.zd.8.5oh4 y2.fv.8.48ia y2.hv.8.3785 y3.i6.8.300w y4.h9.8.6rp5 y4.yr.8.62md y5.fr.8.69ge y6.fz.8.t2l y6.hl.8.2qib y7.gh.8.300w y7.gu.8.2iks y8.ga.8.7ohp ya.fp.8.36xk ya.hh.8.33gc yb.yi.8.cfj4 yc.gy.8.4wqg yc.z8.8.3vx1 yd.fr.8.1i6r ye.g3.8.2wnd ye.gq.8.1xg0 yf.hs.8.6fhc yg.fy.8.1boa yg.fz.8.2az2 yh.hn.8.2i0r yr.p9.9.7 ys.pr.9.5 yv.pp.9.j yz.pj.9.7 z0.pq.9.3 z0.pr.9.7 zd.ps.9.8 fx.rr.a.4 fz.s8.a.3 g4.su.a.g g9.su.a.i gg.su.a.6 gi.u8.a.h gx.su.a.q i0.su.a.4 i3.r7.a.3 yi.q.a.3 yj.44.a.5 yk.5e.a.5 yl.h.a.2 ym.5d.a.b yn.2k.a.4 yo.2t.a.c yp.5d.a.1 yq.7e.a.9 yr.37.a.a ys.9.a.6 yt.43.a.3 yu.1v.a.4 yv.52.a.7 yw.6s.a.7 yx.7x.a.2 yy.5j.a.3 yz.41.a.8 z0.x.a.c z1.x.a.2 z2.5j.a.3 z3.5y.a.4 z4.52.a.4 z5.2f.a.3 z6.41.a.1 z7.6z.a.5 z8.10.a.2 z9.1m.a.7 za.32.a.4 zb.6u.a.5 zc.9.a.5 zd.2z.a.3 ze.6s.a.9 zf.y.a.2 zg.2f.a.5 zh.48.a.2 zi.5y.a.7 zj.6.a.4 zk.5r.a.8 yi.n9.b.1r yj.n9.b.19 yk.n9.b.2i yl.ni.b.v ym.nb.b.19 yn.ne.b.f yo.nk.b.7 yp.nc.b.13 yq.ng.b.m yr.n8.b.x ys.ne.b.9 yt.n8.b.4 yu.n8.b.16 yv.n9.b.2j yw.n9.b.1c yx.n8.b.c yy.nf.b.x yz.nk.b.c z0.nn.b.f z1.n8.b.t z2.zs.b.u z3.nf.b.1h z4.n8.b.a z5.nc.b.23 z6.nc.b.t z7.nb.b.1h z8.n9.b.3e z9.nk.b.f za.na.b.23 zb.ne.b.a zc.nc.b.1f zd.nc.b.v ze.n8.b.l zf.n9.b.15 zg.n8.b.b zh.n8.b.g zi.nf.b.s zj.n8.b.o zk.n8.b.f 8l.sp.e.1.1 8o.qn.e.1.1 8o.u9.e.1.1 8r.tb.e.1.1 8w.u9.e.1 8y.su.e.1 91.uf.e.1 9b.uy.e.1 9f.u9.e.1 ai.sy.e.1 ao.su.e.1.1 aq.u6.e.1 aq.uh.e.1 b0.te.e.1.1 b2.qj.e.1.1 b7.sq.e.1 bk.tb.e.1.1 bo.u9.e.1 bp.vi.e.1.1 bx.v4.e.1 bz.u9.e.1 c1.q9.e.1 cz.rm.e.1 d1.r7.e.1.1 d6.qn.e.1 d6.uq.e.1 wn.5q.e.1 wp.52.e.1 wq.69.e.1 wr.42.e.1 ws.vl.e.1 wu.52.e.1 wx.c.e.1 wx.uq.e.1 wz.3h.e.1 x0.5.e.1 x0.12.e.1 x0.42.e.1 x1.m.e.1 x4.1a.e.1 x4.qf.e.1.1 x5.3l.e.1 x6.tq.e.1 x8.0.e.1 x8.82.e.1 xa.6k.e.1 xb.22.e.1.1 xc.3l.e.1 xg.3b.e.1 xk.29.e.1.1 xk.4j.e.1.1 xo.16.e.1.1 xo.2v.e.1.1 xo.vl.e.1.1 xq.42.e.1 xr.s3.e.1.1 xu.6o.e.1 xw.7u.e.1 xx.5e.e.1 xx.r9.e.1 xy.1l.e.1 xy.26.e.1 y0.u9.e.1.1 y1.m.e.1.1 y1.55.e.1.1 y3.72.e.1 y4.4j.e.1.1 y6.13.e.1 y6.3n.e.1 y6.3s.e.1 y8.3k.e.1 y9.2b.e.1 ya.1i.e.1 yf.s.e.1 yf.5a.e.1 yg.6p.e.1.1 wo.ny.f.1 wq.nt.f.1 xb.nw.f.1 xb.oa.f.1.1 xf.nt.f.2 xn.nt.f.1 xr.nw.f.1 xz.nz.f.2 y2.nz.f.1 y3.o4.f.1 y3.or.f.1 y5.o0.f.1 yc.nr.f.1.1 yc.o5.f.1.1 wx.n9.g.4 x0.n8.g.1 x0.ne.g.2 x0.nf.g.1 xd.ni.g.1 xj.n9.g.6 xq.nb.g.2 xu.nf.g.8 mr.xq.i.1 mr.y2.i.1 mw.xs.i.1 mw.yg.i.1 n2.x3.i.1 n3.x4.i.1 n5.y5.i.1 n7.xe.i.1 ms.r7.j.6 ms.s7.j.5 ms.v4.j.5 mu.r9.j.3 mv.t7.j.4 mw.ss.j.8 mx.t7.j.5 my.rb.j.5 my.uf.j.5 my.up.j.5 mz.qo.j.6 mz.si.j.6 mz.tu.j.6 n1.q9.j.2 n2.sj.j.4 n2.ul.j.4 n3.sb.j.6 n3.t7.j.6 n4.qc.j.4 n4.uz.j.4 n5.r4.j.5 n5.t6.j.5 n7.s7.j.4 ms.qc.k.1xg.1 ms.r7.k.3uw.1 ms.sd.k.rs";
const IXE2 = "mt.rz.k.8iy mx.s4.k.dw mx.sg.k.dw n0.qe.k.7d1 n5.q8.k.74y.1 n6.r6.k.dw n6.ry.k.dw n6.sh.k.6y i9.qb.l.79jz0 i9.u4.l.1suiw ic.ru.l.1f9zg ic.tl.l.1nf47 ic.vy.l.3umss ie.sp.l.2emr5 ie.sx.l.2ieoq ie.vt.l.2sd34 ix.qr.l.nf9e ix.tn.l.qrfv j1.rn.l.lkbh j1.sl.l.6unh j1.u7.l.jgz3 id.r0.m.169t8 ie.sh.m.2qx6h if.sh.m.q0d0 ig.ql.m.1hs2i ig.r3.m.1erhh ig.sz.m.1czah ih.qi.m.1pu9y ih.s6.m.1mz07 is.qr.m.sco0 iv.qf.m.yq3t ix.sh.m.194k7 ix.u4.m.19512 iz.r0.m.mo7y j2.r0.m.740sl j2.r2.m.8mt7h j2.s6.m.cp1b8 wx.j1.n.rs.1 wz.j1.n.5za x3.j1.n.dw x6.j1.n.dw x7.j1.n.3uw.1 xw.j1.n.rs xy.iz.n.ku yc.j1.n.dw ye.j1.n.bko yh.iz.n.1xg yh.j1.n.dw yp.j0.o.255s yp.ja.o.3pyj4 yp.jb.o.2ik14 yp.jc.o.lfls yt.ij.o.7ps yt.j2.o.11ib4 z6.ja.o.255s z6.jb.o.n5c zg.zl.o.9jnfv zg.zl.p.9jnfv ke.z0.q.1z5q8 yn.ki.s.tsj4 yu.ka.s.lyw8 yu.kb.s.or7c yx.kb.s.ir5k z8.ka.s.jg8c z8.kb.s.hh8s zf.ka.s.185i8 zf.kb.s.14cjo db.z4.t.1 fv.yl.u.1 hh.yu.u.1 hs.yu.u.1 hx.zd.u.1 yy.yu.u.1 zj.yu.u.1 qs.or.v.1 qt.o0.v.1 qz.o7.v.1 r6.nx.v.1 rh.nq.v.1 rh.o7.v.1 ri.o1.v.1 rm.oc.v.1 s3.nv.v.1 sa.ok.v.1 sj.od.v.1 su.of.v.1 sw.o4.v.1 sy.ny.v.1 t0.zv.v.1 t8.ob.v.1 tb.oa.v.1 vg.zv.v.1 8.ra.w.z x.rm.w.1x 32.sv.w.1r 4b.rm.w.1n 4b.su.w.1i 5r.rm.w.1x qw.52.w.1m rm.x.w.3v rm.6s.w.1s rt.x.w.2e rt.3y.w.1l rt.4b.w.1j rt.su.w.1f s1.8.w.t ss.un.w.1m su.x.w.2x su.4b.w.1e su.rm.w.1s su.rt.w.1o te.87.w.fq vw.8.w.u vw.8c.w.1v vw.qn.w.1k vw.ra.w.1o vw.sq.w.1r vw.tv.w.1q vz.sq.w.1k w0.sq.w.1r xz.nx.x.1 xz.o2.x.1 y4.nq.x.1.2 y7.ob.x.1.2 y7.oc.x.1.2 y9.o0.x.1.2 yj.o9.y.2.1 yk.nt.y.1.1 yl.nq.y.2.1 ym.oo.y.2.1 yq.nv.y.1.1 yr.nu.y.1.1 yu.ob.y.1.1 yv.oh.y.1.1 yx.oj.y.3.1 yz.ny.y.1.1 z1.o6.y.1.1 z3.nu.y.1.1 z4.o0.y.2.1 z5.nq.y.6.1 z7.ob.y.3.1 z8.of.y.2.1 z9.nt.y.3.1 za.ns.y.3.1 zb.nt.y.2.1 zc.o6.y.1.1 zf.nx.y.1.1 zh.o0.y.1.1 zi.o0.y.1.1 zk.oq.y.1.1 yi.n9.10.4 yj.n9.10.3 yk.n9.10.7 ym.ne.10.5 yn.ne.10.i yp.ne.10.4 yq.ne.10.1 yr.nh.10.1 ys.ne.10.4 yu.nc.10.1 yw.n9.10.5 yx.ne.10.6 yy.n9.10.2 yz.ne.10.f z1.ne.10.7 z3.ne.10.2 z5.nc.10.3 z6.ne.10.4 z7.nl.10.1 z8.n9.10.1 z9.ne.10.5 za.nc.10.2 zb.ne.10.1e zc.nc.10.3 zi.ne.10.1 zj.ne.10.3 wo.nk.11.3 wp.nd.11.1 xf.nh.11.1.2 xh.n9.11.1 xl.ne.11.1.2 xm.nc.11.1 xm.nd.11.1 xz.n9.11.1 y1.ne.11.2.2 y4.ne.11.1.2 y5.n9.11.1 y5.nc.11.5 wo.n8.12.2.2 wp.n8.12.1.2 ww.n8.12.3.2 x6.n8.12.1.2 x7.n8.12.b.2 xa.n8.12.2.2 xc.n8.12.1.2 xg.n8.12.1.2 xl.n8.12.1.2 xm.n8.12.4.2 xo.n8.12.9.2 xr.n8.12.1.2 xx.n8.12.1.2 y0.n8.12.1.2 yg.n8.12.2.2 yh.n8.12.1.2 yi.n9.13.3 yj.n9.13.7 yk.n9.13.3 ym.nc.13.1 yw.n9.13.2 yz.nc.13.1 z1.nc.13.1 z5.nc.13.2 zi.nb.13.1 1s.z1.14.11 20.yn.14.6 2v.yx.14.1 32.yy.14.1 3h.yx.14.2 3y.z1.14.4 48.yx.14.2 5z.zd.14.2 6c.yy.14.8 8i.z1.14.2 qi.gf.14.a qi.yy.14.3 qq.yu.14.7 qw.yy.14.1 qz.gs.14.1 r4.hv.14.3 rd.hh.14.1 rj.z1.14.6 rk.gs.14.5 rk.yy.14.3 rn.gn.14.6 rn.yy.14.7 s2.gf.14.3 s2.gn.14.2 sr.gf.14.2 sz.gs.14.1 t0.hh.14.2 t9.gf.14.3 ti.gf.14.6 ti.z2.14.6 tl.z1.14.3 tr.hh.14.6 tu.g0.14.2 u2.fy.14.4 u7.yy.14.1 ui.fy.14.2 ui.hh.14.1 v3.gf.14.d v3.h8.14.4 v7.gs.14.5 v7.h8.14.5 ve.g0.14.3 vn.gf.14.1 vx.yy.14.1 1w.zd.15.0 2v.yx.15.n5c 7z.yx.15.n5c q9.gf.15.255s qq.gs.15.2gqg qr.yi.15.bko qt.hu.15.5k qz.fy.15.3uw r1.gj.15.n5c r4.i5.15.n5c r5.hu.15.21aw ra.hu.15.b4 rc.hu.15.n5c rd.hu.15.n5c ri.i5.15.255s rj.gf.15.255s rk.gs.15.yq0 rn.yu.15.12kw rq.hh.15.12kw rv.g0.15.12kw rx.h8.15.bko s2.gn.15.bko sa.hz.15.0 sd.gs.15.255s se.hu.15.12w0 si.hu.15.1jk sr.gs.15.bko sy.fy.15.0 t1.z1.15.255s t3.gf.15.1jk t9.yx.15.bko ti.z2.15.12kw tn.gd.15.12kw tu.yy.15.1e5k tw.hu.15.255s u2.h8.15.255s ud.hu.15.12kw ue.fy.15.0 up.hu.15.12qg us.h8.15.1e5k v1.h2.15.0 v7.h8.15.0 v8.hz.15.0 vg.hu.15.1jk vk.hz.15.ccg vx.yy.15.bko w3.hx.15.12kw wh.gf.15.12kw wi.hu.15.rs fy.qz.16.2 h1.w9.16.1 lk.t2.16.9 ll.tk.16.c ll.tp.16.e ll.vf.16.e ln.sw.16.6 lo.sj.16.4 lp.rg.16.4 lp.s7.16.4 lr.ss.16.3 yr.12.16.4 yr.1l.16.3 yr.2e.16.2 yr.4l.16.2 yr.s0.16.3 z4.12.16.1 z4.16.16.1 z4.1m.16.1 z4.1z.16.2 z4.5c.16.1 zh.12.16.2 zh.3w.16.1 zh.q9.16.1 zh.r1.16.1 zh.ug.16.1 6.qa.17.g 6.ro.17.c 6.ss.17.9 9.ss.17.b 2b.sm.17.9 65.t7.17.a 7y.u5.17.9 qh.65.17.9 qj.3u.17.c qj.65.17.b ro.qa.17.c 8n.qe.19.1";
const IXE = [IXE0, IXE1, IXE2].join(" ");

type Nd = { i: number; k: string; name: string; p: string; sub: string; x: number; y: number; sc: number; m: number[]; d: boolean; px: boolean; mon: number; cls: string; ln: number | null };
type Ed = { s: number; t: number; ty: number; v: number; c: number; i: number };
type View = { x: number; y: number; w: number; h: number };
type Theme = ReturnType<typeof useGrokTheme>;
const RS = [RSA, RSB, RSC, RSD].join("\n").split("\n").filter((s: string) => s.length > 0);
const NODES: Nd[] = RS.map((s: string, i: number) => { const a = s.split("|"); return { i, k: a[0], name: a[1], p: a[2], sub: a[3], x: a[4] ? parseInt(a[4], 36) : 0, y: a[5] ? parseInt(a[5], 36) : 0, sc: a[6] ? parseInt(a[6], 36) / 10 : 0, m: a[7] ? a[7].split(".").map((v: string) => parseInt(v, 36)) : [], d: a[4] !== "", px: a[4] !== "", mon: 0, cls: "x", ln: null }; });
LAY.split(" ").forEach((t: string, i: number) => { const a = t.split("."); const n = NODES[i]; if (!n || a.length < 4) return; n.x = parseInt(a[0], 36) / 2; n.y = parseInt(a[1], 36) / 2; n.mon = parseInt(a[2], 36) * 100; n.cls = a[3][0]; n.ln = a[3].length > 1 ? parseInt(a[3].slice(1), 36) / 50 - 1 : null; n.px = true; });
const parseEdges = (src: string): Ed[] => src.split(" ").filter((t: string) => t.length > 0).map((t: string) => { const a = t.split("."); return { s: parseInt(a[0], 36), t: parseInt(a[1], 36), ty: parseInt(a[2], 36), v: parseInt(a[3], 36), c: a[4] ? Number(a[4]) : 0, i: 0 }; }).filter((e: Ed) => e.s < NODES.length && e.t < NODES.length);
const EDGES: Ed[] = parseEdges([ESA, ESB].join(" "));
const XEDGES: Ed[] = parseEdges(IXE);
const ALLE: Ed[] = EDGES.concat(XEDGES);
ALLE.forEach((e: Ed, i: number) => { e.i = i; });
type Dt = { k: string; m: number[]; v: number[]; r0: number; r1: number };
const MA = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!#$%&()*+-;<";
const PLEN: Record<string, number> = { Q: 3, H: 6, Y: 12, C: 24 };
const DATED = new Map<number, Dt>();
[DT0, DT1, DT2, DT3].join(" ").split(" ").forEach((t: string) => {
  const mm = /^([0-9a-z]+)(.)(.*)$/.exec(t);
  if (!mm) return;
  const i = parseInt(mm[1], 36);
  if (mm[2] === "~") { DATED.set(i, { k: "~", m: [], v: [], r0: MA.indexOf(mm[3][0]), r1: MA.indexOf(mm[3][1]) }); return; }
  const m: number[] = [];
  const v: number[] = [];
  mm[3].split(",").forEach((p: string) => { m.push(MA.indexOf(p[0])); v.push(parseInt(p.slice(1), 36)); });
  DATED.set(i, { k: mm[2], m, v, r0: m[0], r1: Math.min(71, m[m.length - 1] + (PLEN[mm[2]] || 1) - 1) });
});
const MONTHS: string[] = Array.from({ length: 72 }, (_x: unknown, i: number) => `${2021 + Math.floor(i / 12)}-${String((i % 12) + 1).padStart(2, "0")}`);
const winVal = (e: Ed, w0: number, w1: number): number => {
  const d = DATED.get(e.i);
  if (!d || (w0 <= 0 && w1 >= 71)) return e.v;
  if (d.k === "~") return d.r1 >= w0 && d.r0 <= w1 ? e.v : 0;
  const L = PLEN[d.k] || 1;
  let s = 0;
  for (let j = 0; j < d.m.length; j++) { const a = Math.max(w0, d.m[j]); const b = Math.min(w1, d.m[j] + L - 1); if (b >= a) s += (d.v[j] * (b - a + 1)) / L; }
  return s;
};
const dateNote = (e: Ed): string => { const d = DATED.get(e.i); if (!d) return "Undated"; const span = d.r0 === d.r1 ? MONTHS[d.r0] : `${MONTHS[d.r0]} to ${MONTHS[d.r1]}`; return d.k === "~" ? `Span ${span}` : d.k === "A" ? `${span} (approx.)` : d.k === "D" ? span : `${span} (spread)`; };
const MONMAX = Math.max(...NODES.map((n: Nd) => n.mon));
const mv = (n: Nd, j: number): number => n.m[j] || 0;
const FULL: View = { x: 0, y: 0, w: 1000, h: 700 };
const FAM = ["Money", "Lobbying", "Revolving door", "Foreign", "Outside & dark money", "Legislative", "Executive", "Ethics & travel", "Social"];
const TY: string[][] = ["Direct contributions|0|$", "PAC indirect (pro rata)|0|$", "JFC transfers (pro rata)|0|$", "Lobbyist → PAC or committee|0|$", "Committee → member|0|$", "PAC officer|0|", "Form 3L bundling|0|$", "Bundler's lobbyist|0|", "Lobbies for client (LD-2 $ share)|1|$", "Client lobbied bill|1|filings", "Client lobbied member's bills|1|bills", "Client lobbied agency|1|reports", "Bill sponsor|1|", "Bill referred to committee|1|", "Former personal staff|2|", "Former committee staff|2|", "Former agency official|2|", "Foreign principal → registrant|3|", "FARA agent of registrant|3|", "FARA contact or mention|3|mentions", "FARA-reported contribution|3|$", "IE supporting|4|$", "IE opposing|4|$", "Lobbyist → super PAC|4|$", "Client org → super PAC|4|$", "Nonprofit → super PAC|4|$", "990 grant|4|$", "990 Schedule C political|4|$", "527 → committee|4|$", "990 officer or director|4|", "Board interlock|4|shared directors", "Committee chair or ranking|5|", "Cosponsorship|5|bills", "Hearing witness|5|", "Org testified to committee|5|appearances", "Caucus member|5|", "OIRA meetings (org)|6|meetings", "OIRA meeting attendee|6|meetings", "WH visitor name match|6|visits", "Regulations.gov comments|6|comments", "Stock trades|7|transactions", "Holding (upper bound)|7|$", "Sponsored travel|7|trips", "CODEL together|7|trips", "X interaction|8|w", "Instagram tag|8|"].map((s: string) => s.split("|"));
const TFAM = TY.map((t: string[]) => Number(t[1]));
const LEAN: Record<string, string> = { R: "Republican", D: "Democrat", I: "Independent", M: "Mixed", U: "Unknown" };
const PARTY_COL: Record<string, string> = { R: "#D62728", D: "#1F77B4", I: "#9467BD", M: "#7F7F7F", U: "#A3A3A3" };
const FAM_COL = ["#2CA02C", "#FF7F0E", "#E377C2", "#17BECF", "#BCBD22", "#6B6ECF", "#E7BA52", "#8C564B", "#A55194"];
const KFAM: Record<string, number> = { C: 0, B: 0, K: 1, F: 3, R: 3, S: 4, N: 4, H: 5, W: 5, U: 5, A: 6 };
const ncol = (n: Nd): string => n.k === "L" || n.k === "M" ? PARTY_COL[n.p] || PARTY_COL.U : FAM_COL[n.k === "N" && n.sub === "Travel sponsor" ? 7 : KFAM[n.k] !== undefined ? KFAM[n.k] : 8];
const LEG: [number, [string, string][]][] = [[0, [["d", "PAC or party committee"], ["d", "Bundler"]]], [1, [["t", "Client or company"]]], [2, []], [3, [["d", "Foreign principal"], ["d", "FARA registrant"]]], [4, [["d", "Super PAC or IE spender"], ["d", "Nonprofit or 527"]]], [5, [["d", "Committee"], ["v", "Bill"], ["h", "Caucus"]]], [6, [["d", "Agency"]]], [7, [["d", "Travel sponsor"]]], [8, []]];
const PRESETS: Record<string, number[]> = { all: [0, 71], c24: [24, 47], c26: [48, 71], y23: [24, 35], y24: [36, 47], y25: [48, 59], y26: [60, 71] };
const DATING: string[][] = [
  ["Direct contributions", "FEC receipt date and LD-203 contribution date, item by item", "Each item is capped at $7,000 before it is added; LD-203 items to party committees count ×0.5 and PAC-sourced LD-203 items ×0.5, then ×0.5 again in the pair total, as in the all-time score. FEC memo rows, low-confidence matches and party committees are excluded, and LD-203 items that repeat an FEC row are dropped."],
  ["PAC indirect (pro rata)", "The lobbyist's own PAC contribution dates (approximate)", "The pro-rata amount is spread over the months of the lobbyist's PAC gifts."],
  ["JFC transfers (pro rata)", "The lobbyist's gifts to that JFC in the cycle", "Credited amounts follow those gift months; with no dated gift, they are spread over the 24 months of the cycle."],
  ["Lobbyist → PAC, Committee → member", "FEC receipt date; FEC Schedule B (pas2) date", "Summed by month."],
  ["Form 3L bundling", "Half-year report period", "Spread evenly over its 6 months."],
  ["LD-2 $ share, client → bill, client → agency", "LD-2 report quarter", "Spread evenly over the quarter's 3 months."],
  ["FARA contacts and contributions", "Statement stamp date; contribution date", "Summed by month. Principal → registrant and agent ties use the registration-to-termination span."],
  ["IEs supporting or opposing", "Dissemination date, else expenditure date", "Summed by month."],
  ["Lobbyist, client and 527 money to super PACs or 527s", "FEC receipt date; IRS 8872 date", "Summed by month. Nonprofit → super PAC totals are by cycle and spread over its 24 months."],
  ["990 grants and Schedule C", "Tax period", "Spread over the 12 months ending at the tax-period end."],
  ["Testimony, OIRA meetings, stock trades, travel, X, Instagram", "Hearing, meeting, transaction, departure or post date", "Counted by month. Senate trips and CODELs carry only years and are spread over them; org testimony and White House visit matches use their first-to-last span."],
  ["Undated", "PAC officer, bundler's lobbyist, member's-bills reach, bill sponsor and committee, revolving door, 990 officers, board interlocks, committee seats, cosponsorship, caucuses, dockets, holdings", "Always shown and marked Undated. Holdings are left out of window money totals."],
];
const KIND: Record<string, string> = { L: "Lobbyist", M: "Member", K: "Client or company", S: "Super PAC or IE spender", C: "PAC or party committee", N: "Nonprofit, 527 or sponsor", F: "Foreign principal", R: "FARA registrant", A: "Agency", H: "Congressional committee", W: "Bill", U: "Caucus", B: "Bundler" };
const KORD = "MLKSCNFRAHWUB";
const CONF = ["High", "Medium", "Low"];
const usd = (v: number): string => "$" + Math.round(v).toLocaleString("en-US");
const usdM = (v: number): string => "$" + (v / 1e6).toFixed(2) + "M";
const fmtV = (e: Ed): string => { const u = TY[e.ty][2]; return u === "$" ? usd(e.v) : u === "w" ? `weight ${e.v / 4}` : u ? `${e.v.toLocaleString("en-US")} ${u}` : ""; };
const LOBS = NODES.filter((n: Nd) => n.k === "L");
const MEMS = NODES.filter((n: Nd) => n.k === "M");
const CLIS = NODES.filter((n: Nd) => n.k === "K");
const memLob = (n: Nd): number => (mv(n, 1) + mv(n, 2) + mv(n, 3)) * 100;
const nodeScore = (n: Nd, by: string): number => n.k === "L" ? (by === "money" ? mv(n, 1) / 10 : n.sc) : n.sc;

function radius(n: Nd, by: string): number {
  if (by === "money") return 1.8 + 8.2 * Math.pow(Math.max(0, Math.min(1, (Math.log10(1 + n.mon) - 3) / (Math.log10(1 + MONMAX) - 3))), 1.3);
  if (n.k === "L" || n.k === "M" || n.k === "K") return 1.6 + 9 * Math.pow(Math.max(0, Math.min(1, (nodeScore(n, by) - 35) / 55)), 2);
  if (n.k === "S") return 2 + 7 * Math.sqrt(Math.min(1, mv(n, 0) / 294000));
  if (n.k === "F" || n.k === "R") return 2 + 6 * Math.sqrt(Math.min(1, mv(n, 0) / 520));
  return 3.2;
}

function NetworkSvg(props: { view: View; setView: (v: View) => void; edges: Ed[]; shown: number[]; sels: number[]; lit: Set<number>; hi: (e: Ed) => boolean; below: (e: Ed) => boolean; ev: (e: Ed) => number; owner: Map<number, number[]>; onSelect: (i: number | null, add: boolean) => void; by: string; theme: Theme }) {
  const { view, setView, edges, shown, sels, lit, hi, below, ev, owner, onSelect, by, theme } = props;
  const ref = useRef<SVGSVGElement>(null);
  const viewRef = useRef<View>(view);
  viewRef.current = view;
  const drag = useRef<{ x: number; y: number; vx: number; vy: number; moved: boolean } | null>(null);
  const moved = useRef<boolean>(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const h = (e: WheelEvent) => {
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault();
      const rect = el.getBoundingClientRect();
      const fx = (e.clientX - rect.left) / rect.width;
      const fy = (e.clientY - rect.top) / rect.height;
      const v = viewRef.current;
      const w = Math.min(1400, Math.max(60, v.w * (e.deltaY > 0 ? 1.15 : 1 / 1.15)));
      setView({ x: v.x + fx * (v.w - w), y: v.y + fy * (v.h - w * 0.7), w, h: w * 0.7 });
    };
    el.addEventListener("wheel", h, { passive: false });
    return () => el.removeEventListener("wheel", h);
  }, [setView]);
  const z = view.w / 1000;
  const sz = Math.sqrt(z);
  const active = sels.length > 0;
  const multi = sels.length > 1;
  const isSel = new Set<number>(sels);
  const hiEdges = active ? edges.filter((e: Ed) => hi(e)) : [];
  const loEdges = active ? edges.filter((e: Ed) => !hi(e)) : edges;
  const shownSorted = shown.slice().sort((a: number, b: number) => radius(NODES[a], by) - radius(NODES[b], by));
  const shownSet = new Set<number>(shown);
  const litNb = Array.from(lit).filter((i: number) => !isSel.has(i) && shownSet.has(i));
  const shared = (i: number): boolean => (owner.get(i) || []).length > 1;
  const labels = active ? sels.filter((i: number) => shownSet.has(i)).concat(litNb.filter((i: number) => multi && shared(i)), litNb.filter((i: number) => !(multi && shared(i)))).slice(0, multi ? 80 : 61) : shownSorted.slice(-30);
  const addKey = (ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }): boolean => ev.shiftKey || ev.metaKey || ev.ctrlKey;
  const tag = (i: number): string => {
    if (!multi) return NODES[i].name;
    const k = sels.indexOf(i);
    if (k >= 0) return `${k + 1} · ${NODES[i].name}`;
    const o = owner.get(i) || [];
    return o.length > 1 ? `${NODES[i].name} ◆${o.map((s: number) => s + 1).join("+")}` : o.length === 1 ? `${NODES[i].name} · ${o[0] + 1}` : NODES[i].name;
  };
  const ew = (e: Ed): number => TY[e.ty][2] === "$" ? 0.4 + 1.6 * Math.max(0, (Math.log10(Math.max(1, ev(e))) - 2) / 6) : TFAM[e.ty] === 8 ? 1.4 : 0.8;
  const dash = (e: Ed): string | undefined => e.c === 2 ? "2 3" : e.c === 1 ? "6 3" : undefined;
  const nodeEl = (i: number, faded: boolean) => {
    const n = NODES[i];
    const r = radius(n, by) * sz;
    const me = isSel.has(i);
    const common = { fill: ncol(n), fillOpacity: faded ? 0.12 : 0.95, stroke: theme.bg.base, strokeWidth: 0.6, vectorEffect: "non-scaling-stroke" as const, style: { cursor: "pointer" }, onClick: (ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (!moved.current) onSelect(i, addKey(ev)); } };
    let shape: ReactNode;
    if (n.k === "L") shape = <circle cx={n.x} cy={n.y} r={r} {...common} />;
    else if (n.k === "M") shape = <rect x={n.x - r * 0.9} y={n.y - r * 0.9} width={r * 1.8} height={r * 1.8} rx={r * 0.2} {...common} />;
    else if (n.k === "K") shape = <polygon points={`${n.x},${n.y - r * 1.2} ${n.x + r * 1.1},${n.y + r * 0.8} ${n.x - r * 1.1},${n.y + r * 0.8}`} {...common} />;
    else if (n.k === "W") shape = <polygon points={`${n.x},${n.y + r * 1.2} ${n.x + r * 1.1},${n.y - r * 0.8} ${n.x - r * 1.1},${n.y - r * 0.8}`} {...common} />;
    else if (n.k === "U") shape = <polygon points={[0, 1, 2, 3, 4, 5].map((q: number) => `${n.x + r * 1.15 * Math.cos(q * Math.PI / 3)},${n.y + r * 1.15 * Math.sin(q * Math.PI / 3)}`).join(" ")} {...common} />;
    else shape = <polygon points={`${n.x},${n.y - r * 1.2} ${n.x + r * 1.2},${n.y} ${n.x},${n.y + r * 1.2} ${n.x - r * 1.2},${n.y}`} {...common} />;
    const ring = me ? <circle cx={n.x} cy={n.y} r={r * 1.3 + 3 * z} fill="none" stroke={theme.text.primary} strokeWidth={2.5} vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} /> : multi && !faded && shared(i) ? <circle cx={n.x} cy={n.y} r={r * 1.3 + 2.5 * z} fill="none" stroke={theme.text.primary} strokeWidth={1.3} strokeDasharray="3 2" vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} /> : null;
    return <g key={i}>{shape}{ring}<title>{`${n.name} (${KIND[n.k]})`}</title></g>;
  };
  return (
    <svg ref={ref} viewBox={`${view.x} ${view.y} ${view.w} ${view.h}`} width="100%" style={{ display: "block", border: `1px solid ${theme.border.default}`, borderRadius: 12, background: theme.bg.base, cursor: "grab", userSelect: "none" }}
      onPointerDown={(e: PointerEvent<SVGSVGElement>) => { drag.current = { x: e.clientX, y: e.clientY, vx: view.x, vy: view.y, moved: false }; }}
      onPointerMove={(e: PointerEvent<SVGSVGElement>) => {
        const d = drag.current;
        if (!d || !ref.current) return;
        const dx = e.clientX - d.x;
        const dy = e.clientY - d.y;
        if (Math.abs(dx) + Math.abs(dy) > 4) d.moved = true;
        if (!d.moved) return;
        const s = view.w / ref.current.getBoundingClientRect().width;
        setView({ x: d.vx - dx * s, y: d.vy - dy * s, w: view.w, h: view.h });
      }}
      onPointerUp={() => { moved.current = drag.current ? drag.current.moved : false; drag.current = null; }}
      onPointerLeave={() => { drag.current = null; }}>
      <rect x={-2000} y={-2000} width={5000} height={5000} fill="transparent" onClick={(ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (!moved.current) onSelect(null, addKey(ev)); }} />
      {(["D", "X", "R"] as string[]).map((c: string) => { const b = BUB[c]; return <g key={c} style={{ pointerEvents: "none" }}><ellipse cx={b[0]} cy={b[1]} rx={b[2] + 14} ry={b[3] + 14} fill={theme.fill.hover} stroke={theme.border.weak} strokeWidth={1} vectorEffect="non-scaling-stroke" /><text x={b[0]} y={b[1] - b[3] - 22} textAnchor="middle" fontSize={c === "X" ? 11 : 14} fontWeight={600} fill={theme.text.tertiary} style={{ fontFamily: theme.font.family }}>{c === "D" ? "Democratic" : c === "R" ? "Republican" : "Independent, mixed, non-partisan"}</text></g>; })}
      {loEdges.map((e: Ed) => <line key={`e${e.i}`} x1={NODES[e.s].x} y1={NODES[e.s].y} x2={NODES[e.t].x} y2={NODES[e.t].y} stroke={FAM_COL[TFAM[e.ty]]} strokeOpacity={active ? 0.05 : 0.35} strokeWidth={ew(e)} strokeDasharray={dash(e)} vectorEffect="non-scaling-stroke" />)}
      {shownSorted.filter((i: number) => active && !isSel.has(i) && !lit.has(i)).map((i: number) => nodeEl(i, true))}
      {hiEdges.map((e: Ed) => <line key={`c${e.i}`} x1={NODES[e.s].x} y1={NODES[e.s].y} x2={NODES[e.t].x} y2={NODES[e.t].y} stroke={theme.bg.base} strokeOpacity={0.85} strokeWidth={Math.max(2.2, ew(e) * 1.9) + 2.5} vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} />)}
      {hiEdges.map((e: Ed) => <line key={`h${e.i}`} x1={NODES[e.s].x} y1={NODES[e.s].y} x2={NODES[e.t].x} y2={NODES[e.t].y} stroke={FAM_COL[TFAM[e.ty]]} strokeOpacity={below(e) ? 0.6 : 1} strokeWidth={Math.max(2.2, ew(e) * 1.9)} strokeDasharray={below(e) ? "4 4" : dash(e)} vectorEffect="non-scaling-stroke"><title>{`${NODES[e.s].name} → ${NODES[e.t].name}: ${TY[e.ty][0]}${below(e) ? ` (${CONF[e.c].toLowerCase()} confidence, below the filter)` : ""}`}</title></line>)}
      {shownSorted.filter((i: number) => !active || isSel.has(i) || lit.has(i)).map((i: number) => nodeEl(i, false))}
      {labels.map((i: number) => {
        const n = NODES[i];
        const r = radius(n, by) * sz;
        return <text key={`t${i}`} x={n.x + r * 1.3 + 4 * z} y={n.y + 3 * z} fontSize={10 * z} fontWeight={isSel.has(i) || (multi && shared(i)) ? 600 : 400} fill={theme.text.primary} stroke={theme.bg.base} strokeWidth={3 * z} paintOrder="stroke" style={{ pointerEvents: "none", fontFamily: theme.font.family }}>{tag(i)}</text>;
      })}
    </svg>
  );
}

function props(n: Nd): { label: string; value: ReactNode }[] {
  const P = (label: string, value: string) => ({ label, value });
  const hm = (h: number, m: number) => `${h} high, ${m} medium`;
  if (n.k === "L") return [P("Firm or employer", n.sub), P("Party lean", LEAN[n.p]), P("DC influence score", `${n.sc.toFixed(1)} (rank ${mv(n, 0)})`), P("Direct + PAC money score", `${(mv(n, 1) / 10).toFixed(1)} (rank ${mv(n, 2).toLocaleString("en-US")} of 21,408)`), P("Direct-only money score", (mv(n, 3) / 10).toFixed(1)),
    P("LD-2 attributed $ 2023–26", usd(mv(n, 5) * 1000)), P("Clients, bills, agencies lobbied", `${mv(n, 6)} clients, ${mv(n, 7)} bills, ${mv(n, 8)} agencies`), P("Scored $ to members", `${usd(mv(n, 9) * 100)} to ${mv(n, 10)} members`), P("$ to PACs and committees", usd(mv(n, 11) * 100)), P("Indirect via PACs and JFCs", usd(mv(n, 12) * 100)),
    P("Former staff of current members", hm(mv(n, 13), mv(n, 14))), P("Former member of Congress", mv(n, 15) === 2 ? "Yes (high)" : mv(n, 15) === 1 ? "Yes (medium)" : "No"), P("Super PAC giving", `${usd(mv(n, 16) * 100)} high or medium, ${usd(mv(n, 25) * 100)} low`), P("FARA agent registrations", hm(mv(n, 17), mv(n, 18))),
    P("OIRA meetings", `${mv(n, 19)} high, ${mv(n, 20)} low`), P("WH visitor name matches (low)", String(mv(n, 21))), P("Hearing testimony", `${mv(n, 22)} high, ${mv(n, 23)} low`), P("990 officer or board roles", String(mv(n, 24))), P("X weighted degree", String(mv(n, 4) / 4))];
  if (n.k === "M") return [P("Seat", n.sub), P("Party", LEAN[n.p]), P("Exposure score", `${n.sc.toFixed(1)} (rank ${mv(n, 20)} of 539)`), P("Lobbyist $ incl. indirect", `${usd(memLob(n))} (rank ${mv(n, 0)}): direct ${usd(mv(n, 1) * 100)}, PACs ${usd(mv(n, 2) * 100)}, JFCs ${usd(mv(n, 3) * 100)}`), P("Lobbyists giving", String(mv(n, 4))),
    P("Independent expenditures", `${usd(mv(n, 5) * 1000)} supporting, ${usd(mv(n, 6) * 1000)} opposing`), P("Ex-staffers now lobbying", hm(mv(n, 7), mv(n, 8))), P("Clients lobbying their sponsored bills", mv(n, 9).toLocaleString("en-US")), P("FARA registrants contacting", hm(mv(n, 10), mv(n, 11))), P("FARA-reported contributions", usd(mv(n, 12) * 100)),
    P("Sponsored trips", String(mv(n, 13))), P("Lobbying companies traded or held", `${mv(n, 14)} companies, ${mv(n, 15)} transactions`), P("Committees, caucuses, CODEL partners", `${mv(n, 16)}, ${mv(n, 17)}, ${mv(n, 18)}`), P("X ties", String(mv(n, 19)))];
  if (n.k === "K") return [P("Client score", `${n.sc.toFixed(1)} (rank ${mv(n, 0)})`), P("LD-2 spend 2023–26", usd(mv(n, 1) * 1000)), P("Bills lobbied", String(mv(n, 2))), P("Members sponsoring lobbied bills", String(mv(n, 3))), P("Super PAC giving", usd(mv(n, 4) * 1000)), P("OIRA meetings", String(mv(n, 5))),
    P("Witness appearances", String(mv(n, 6))), P("Sponsored trips", String(mv(n, 7))), P("Members trading / holding", `${mv(n, 8)} / ${mv(n, 9)}`), P("Regulations.gov dockets (comments)", `${mv(n, 10)} (${mv(n, 11)})`), P("Agencies lobbied", String(mv(n, 12)))];
  if (n.k === "S") return [P("Type", n.sub), P("Lean", LEAN[n.p]), P("IE spending", usd(mv(n, 0) * 1000)), P("Received from drawn lobbyists, clients and nonprofits", usd(mv(n, 1) * 100))];
  if (n.k === "C") return [P("Committee type", n.sub), P("Lean", LEAN[n.p]), P("$ from universe lobbyists", usd(mv(n, 0) * 100)), P("Lobbyists giving", String(mv(n, 1)))];
  if (n.k === "F") return [P("Country", n.sub), P("Government principal", mv(n, 1) ? "Yes" : "No"), P("Current members in contact reports", String(mv(n, 0)))];
  if (n.k === "W") return [P("Bill", n.sub), P("Sponsor party", LEAN[n.p]), P("Clients lobbying it", String(mv(n, 0))), P("Became law", mv(n, 1) ? "Yes" : "No")];
  const lab: Record<string, string> = { N: "Flow total ($K)", R: "Members mentioned", A: "LD-2 + OIRA reports", H: "Committee seats", U: "Members", B: "Bundled ($K)" };
  if (n.k === "N" && n.sub === "Travel sponsor") return [P("Type", "Travel sponsor (trip counts are on its edges)")];
  return [P("Type", n.sub || KIND[n.k]), P(lab[n.k] || "Score", mv(n, 0).toLocaleString("en-US"))];
}

export default function App() {
  const theme = useGrokTheme();
  const [famOn, setFamOn] = useState<boolean[]>(FAM.map(() => true));
  const [tyOn, setTyOn] = useState<boolean[]>(TY.map(() => true));
  const [detail, setDetail] = useState<boolean>(false);
  const [conf, setConf] = useState<string>("0");
  const [minUsd, setMinUsd] = useState<string>("0");
  const [minScore, setMinScore] = useState<string>("0");
  const [mParty, setMParty] = useState<string>("all");
  const [lean, setLean] = useState<string>("all");
  const [by, setBy] = useState<string>("money");
  const [wp, setWp] = useState<string>("all");
  const [wFrom, setWFrom] = useState<string>("2021-01");
  const [wTo, setWTo] = useState<string>("2026-12");
  const [lowSel, setLowSel] = useState<boolean>(true);
  const [sels, setSels] = useState<number[]>([]);
  const [hl, setHl] = useState<string>("all");
  const [q, setQ] = useState<string>("");
  const [view, setView] = useState<View>(FULL);
  const [lSort, setLSort] = useState<string>("dc");
  const [lAll, setLAll] = useState<boolean>(false);
  const [mSort, setMSort] = useState<string>("exp");
  const [mAll, setMAll] = useState<boolean>(false);
  const [kAll, setKAll] = useState<boolean>(false);

  const cl = Number(conf);
  const minU = Number(minUsd) || 0;
  const minS = Number(minScore) || 0;
  const nodeOk = (n: Nd): boolean => n.k === "L" ? (lean === "all" || n.p === lean) && n.sc >= minS : n.k === "M" ? mParty === "all" || n.p === mParty : true;
  const w0 = Math.max(0, MONTHS.indexOf(wFrom));
  const w1 = Math.max(w0, MONTHS.indexOf(wTo));
  const allTime = w0 <= 0 && w1 >= 71;
  const WV = useMemo(() => ALLE.map((e: Ed) => winVal(e, w0, w1)), [w0, w1]);
  const ev = (e: Ed): number => WV[e.i];
  const inWin = (e: Ed): boolean => allTime || !DATED.has(e.i) || WV[e.i] > 0;
  const winLabel = allTime ? "all time" : w0 === w1 ? MONTHS[w0] : `${MONTHS[w0]} to ${MONTHS[w1]}`;
  const layerBase = (e: Ed): boolean => famOn[TFAM[e.ty]] && tyOn[e.ty] && inWin(e) && (TY[e.ty][2] !== "$" || ev(e) >= minU);
  const layerOk = (e: Ed): boolean => layerBase(e) && e.c <= cl;
  const below = (e: Ed): boolean => e.c > cl;
  const visEdges = EDGES.filter((e: Ed) => layerOk(e) && nodeOk(NODES[e.s]) && nodeOk(NODES[e.t]));
  const sel = sels.length === 1 ? sels[0] : null;
  const multi = sels.length > 1;
  const isSel = new Set<number>(sels);
  const touch = (e: Ed): boolean => isSel.has(e.s) || isSel.has(e.t);
  const selAll = sels.length === 0 ? [] : ALLE.filter((e: Ed) => touch(e));
  const selTies = selAll.filter((e: Ed) => layerBase(e) && (lowSel || e.c <= cl) && (isSel.has(e.s) || nodeOk(NODES[e.s])) && (isSel.has(e.t) || nodeOk(NODES[e.t])));
  const visSet = new Set<Ed>(visEdges);
  const drawEdges = visEdges.concat(selTies.filter((e: Ed) => !visSet.has(e) && NODES[e.s].px && NODES[e.t].px));
  const shownSet = new Set<number>();
  drawEdges.forEach((e: Ed) => { shownSet.add(e.s); shownSet.add(e.t); });
  sels.forEach((s: number) => { if (NODES[s].px) shownSet.add(s); });
  const shown = Array.from(shownSet);
  const tyCount = TY.map((_t: string[], j: number) => visEdges.filter((e: Ed) => e.ty === j).length);
  const famCount = FAM.map((_f: string, j: number) => visEdges.filter((e: Ed) => TFAM[e.ty] === j).length);
  const nbrs = new Set<number>();
  const ties: Ed[] = [];
  if (sel !== null) selTies.forEach((e: Ed) => { ties.push(e); nbrs.add(e.s === sel ? e.t : e.s); });
  const owner = new Map<number, number[]>();
  selTies.forEach((e: Ed) => [[e.s, e.t], [e.t, e.s]].forEach((p: number[]) => {
    if (!isSel.has(p[0]) || isSel.has(p[1])) return;
    const o = owner.get(p[1]) || [];
    const k = sels.indexOf(p[0]);
    if (o.indexOf(k) < 0) { o.push(k); o.sort((a: number, b: number) => a - b); owner.set(p[1], o); }
  }));
  const sharedIds = Array.from(owner.keys()).filter((i: number) => (owner.get(i) || []).length > 1);
  const isShared = (i: number): boolean => (owner.get(i) || []).length > 1;
  const hiE = (e: Ed): boolean => {
    if (!touch(e)) return false;
    if (!multi || hl === "all") return true;
    if (hl === "shared") return (isSel.has(e.s) && isSel.has(e.t)) || isShared(e.s) || isShared(e.t);
    const s = sels[Number(hl)];
    return e.s === s || e.t === s;
  };
  const lit = new Set<number>();
  if (sel !== null) nbrs.forEach((i: number) => lit.add(i));
  if (multi) drawEdges.forEach((e: Ed) => { if (hiE(e)) { lit.add(e.s); lit.add(e.t); } });
  const scrollMap = () => { if (typeof document !== "undefined") { const el = document.getElementById("map"); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); } };
  const fitTo = (ids: number[]) => {
    const ps = ids.map((i: number) => NODES[i]).filter((n: Nd) => n.px);
    if (ps.length === 0) return;
    const xs = ps.map((n: Nd) => n.x);
    const ys = ps.map((n: Nd) => n.y);
    const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const w = Math.min(1400, Math.max(200, (x1 - x0) * 1.15 + 60, ((y1 - y0) * 1.15 + 60) / 0.7));
    setView({ x: (x0 + x1) / 2 - w / 2, y: (y0 + y1) / 2 - w * 0.35, w, h: w * 0.7 });
  };
  const fitSel = () => fitTo(sels.concat(Array.from(lit)));
  const focus = (i: number) => {
    const n = NODES[i];
    setSels([i]);
    setHl("all");
    if (n.px) setView({ x: n.x - 300, y: n.y - 210, w: 600, h: 420 });
    scrollMap();
  };
  const toggleSel = (i: number) => { setHl("all"); setSels(sels.indexOf(i) >= 0 ? sels.filter((s: number) => s !== i) : sels.concat([i])); };
  const pick = (i: number | null, add: boolean) => { if (i === null) { if (!add) setSels([]); return; } if (add) toggleSel(i); else { setSels([i]); setHl("all"); } };
  const nameCell = (n: Nd): ReactNode => <span style={{ cursor: "pointer", textDecoration: "underline", textDecorationColor: theme.border.strong, textUnderlineOffset: 3 }} onClick={(ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (ev.shiftKey || ev.metaKey || ev.ctrlKey) toggleSel(n.i); else focus(n.i); }}>{n.name}</span>;
  const zoomBy = (k: number) => { const w = Math.min(1400, Math.max(60, view.w * k)); setView({ x: view.x + (view.w - w) / 2, y: view.y + (view.h - w * 0.7) / 2, w, h: w * 0.7 }); };
  const qq = q.trim().toLowerCase();
  const allMatches = qq.length >= 2 ? NODES.filter((n: Nd) => n.name.toLowerCase().includes(qq)) : [];
  const matches = allMatches.slice(0, 40);
  const selectAll = () => { setHl("all"); setSels(sels.concat(matches.map((n: Nd) => n.i).filter((i: number) => sels.indexOf(i) < 0))); };
  const preset = (f: number[] | null) => setFamOn(FAM.map((_f: string, j: number) => f === null || f.indexOf(j) >= 0));
  const selN = sel !== null ? NODES[sel] : null;
  const isMoney = (e: Ed): boolean => TY[e.ty][2] === "$";
  const counted = (e: Ed): boolean => isMoney(e) && (allTime || DATED.has(e.i));
  const moneyOf = (es: Ed[]): number => es.reduce((t: number, e: Ed) => t + (counted(e) ? ev(e) : 0), 0);
  const undatedMoney = selTies.reduce((t: number, e: Ed) => t + (isMoney(e) && !counted(e) ? e.v : 0), 0);
  const confMoney = [0, 1, 2].map((c: number) => moneyOf(selTies.filter((e: Ed) => e.c === c)));
  const nBelow = selTies.filter((e: Ed) => below(e)).length;
  const hidWin = selAll.filter((e: Ed) => !inWin(e)).length;
  const fmtE = (e: Ed): string => { const u = TY[e.ty][2]; const v = ev(e); return u === "$" ? usd(v) : u === "w" ? `weight ${+(v / 4).toFixed(2)}` : u ? `${v >= 1 || v === 0 ? Math.round(v).toLocaleString("en-US") : "<1"} ${u}` : ""; };
  const setPreset = (p: string) => { setWp(p); const r = PRESETS[p]; if (r) { setWFrom(MONTHS[r[0]]); setWTo(MONTHS[r[1]]); } };
  const tiesOf = (s: number): Ed[] => selTies.filter((e: Ed) => e.s === s || e.t === s);
  const between = selTies.filter((e: Ed) => isSel.has(e.s) && isSel.has(e.t));
  const sumRows = sels.map((s: number, k: number) => { const st = tiesOf(s); const nb = new Set<number>(st.map((e: Ed) => (e.s === s ? e.t : e.s))); return [String(k + 1), nameCell(NODES[s]), KIND[NODES[s].k], String(st.length), String(nb.size), String(Array.from(nb).filter((i: number) => isShared(i)).length), usd(moneyOf(st))]; });
  const combRow = ["", "Combined (each tie once)", "", String(selTies.length), String(owner.size), String(sharedIds.length), usd(moneyOf(selTies))];
  const sharedRows = sharedIds.slice().sort((a: number, b: number) => (owner.get(b) || []).length - (owner.get(a) || []).length || moneyOf(selTies.filter((e: Ed) => e.s === b || e.t === b)) - moneyOf(selTies.filter((e: Ed) => e.s === a || e.t === a))).slice(0, 60).map((i: number) => { const st = selTies.filter((e: Ed) => e.s === i || e.t === i); return [nameCell(NODES[i]), KIND[NODES[i].k], LEAN[NODES[i].p] || "", (owner.get(i) || []).map((k: number) => String(k + 1)).join(", "), String(st.length), usd(moneyOf(st))]; });
  const nPlaced = NODES.filter((n: Nd) => !n.d && XEDGES.some((e: Ed) => e.s === n.i || e.t === n.i)).length;
  const nIdx = NODES.filter((n: Nd) => !n.d).length;
  const clsCount = { d: NODES.filter((n: Nd) => n.cls === "d").length, r: NODES.filter((n: Nd) => n.cls === "r").length, x: NODES.filter((n: Nd) => n.cls === "x").length };

  const lKey = (n: Nd): number => lSort === "money" ? mv(n, 1) : lSort === "d" ? mv(n, 3) : lSort === "ld2" ? mv(n, 5) : lSort === "usd" ? mv(n, 9) : lSort === "rev" ? mv(n, 13) * 2 + mv(n, 14) : lSort === "x" ? mv(n, 4) : n.sc;
  const lRows = LOBS.slice().sort((a: Nd, b: Nd) => lKey(b) - lKey(a)).slice(0, lAll ? 999 : 50).map((n: Nd, i: number) => [String(i + 1), nameCell(n), n.sub, n.p, `${n.sc.toFixed(1)} (#${mv(n, 0)})`, `${(mv(n, 1) / 10).toFixed(1)} (#${mv(n, 2)})`, (mv(n, 3) / 10).toFixed(1), usd(mv(n, 5) * 1000), usd(mv(n, 9) * 100), String(mv(n, 6)), String(mv(n, 7)), `${mv(n, 13)}/${mv(n, 14)}`, `${mv(n, 17)}/${mv(n, 18)}`, String(mv(n, 19)), String(mv(n, 4) / 4), n.d ? "Drawn" : "Indexed"]);
  const mKey = (n: Nd): number => mSort === "lob" ? memLob(n) : mSort === "ie" ? mv(n, 5) + mv(n, 6) : mSort === "staff" ? mv(n, 7) * 2 + mv(n, 8) : mSort === "fara" ? mv(n, 10) * 2 + mv(n, 11) : mSort === "trade" ? mv(n, 15) : mSort === "trips" ? mv(n, 13) : n.sc;
  const mRows = MEMS.slice().sort((a: Nd, b: Nd) => mKey(b) - mKey(a)).slice(0, mAll ? 999 : 50).map((n: Nd) => [String(mv(n, 20)), nameCell(n), n.p, n.sub, n.sc.toFixed(1), usd(memLob(n)), usd(mv(n, 5) * 1000), usd(mv(n, 6) * 1000), `${mv(n, 7)}/${mv(n, 8)}`, mv(n, 9).toLocaleString("en-US"), `${mv(n, 10)}/${mv(n, 11)}`, String(mv(n, 13)), String(mv(n, 15)), String(mv(n, 19)), n.d ? "Drawn" : "Indexed"]);
  const kRows = CLIS.slice().sort((a: Nd, b: Nd) => b.sc - a.sc).slice(0, kAll ? 999 : 40).map((n: Nd) => [String(mv(n, 0)), nameCell(n), n.sc.toFixed(1), usd(mv(n, 1) * 1000), String(mv(n, 2)), String(mv(n, 3)), usd(mv(n, 4) * 1000), String(mv(n, 5)), String(mv(n, 6)), String(mv(n, 7)), `${mv(n, 8)}/${mv(n, 9)}`, n.d ? "Drawn" : "Indexed"]);
  const top = (k: string, f: (n: Nd) => number, c: number): Nd[] => NODES.filter((n: Nd) => n.k === k).sort((a: Nd, b: Nd) => f(b) - f(a)).slice(0, c);
  const kindRows = KORD.split("").map((k: string) => { const all = NODES.filter((n: Nd) => n.k === k); const dr = all.filter((n: Nd) => n.d).length; return [KIND[k], String(dr), String(all.length - dr), String(all.length)]; });
  const famRows = FAM.map((f: string, j: number) => [f, TY.map((t: string[], k: number) => (TFAM[k] === j ? `${t[0]} ${EDGES.filter((e: Ed) => e.ty === k).length}` : "")).filter((s: string) => s).join(" · "), String(EDGES.filter((e: Ed) => TFAM[e.ty] === j).length)]);
  const nDrawn = NODES.filter((n: Nd) => n.d).length;
  const swatch = (c: string, label: string, shape: string) => (
    <span key={label + shape} style={{ display: "inline-flex", alignItems: "center", gap: 6, color: theme.text.secondary, fontSize: 13 }}>
      <svg width="12" height="12" viewBox="0 0 12 12">{shape === "c" ? <circle cx="6" cy="6" r="5" fill={c} /> : shape === "s" ? <rect x="1" y="1" width="10" height="10" rx="2" fill={c} /> : shape === "t" ? <polygon points="6,0 12,11 0,11" fill={c} /> : shape === "v" ? <polygon points="6,12 12,1 0,1" fill={c} /> : shape === "h" ? <polygon points="12,6 9,11.2 3,11.2 0,6 3,0.8 9,0.8" fill={c} /> : shape === "l" ? <line x1="0" y1="6" x2="12" y2="6" stroke={c} strokeWidth="2.5" /> : <polygon points="6,0 12,6 6,12 0,6" fill={c} />}</svg>{label}
    </span>
  );

  return (
    <Page title="DC influence map: lobbyists, money and Congress" summary="One map of every public layer collected so far: lobbying, money, the revolving door, foreign agents, outside and dark money, legislative, executive, ethics and travel, and social ties, for 21,408 lobbyists and 539 members of Congress." width="full" sources={["https://github.com/4lex-4shaw/gop-lobby-graph", "https://lda.gov (LD-2 and LD-203, 2023Q1–2026Q3)", "https://www.fec.gov/data/browse-data/?tab=bulk-data and OpenFEC (contributions, IEs, committees)", "https://efile.fara.gov (FARA registrations and supplemental statements)", "IRS Form 990 e-file and Form 8872 (527s); SEC proxy filings (boards)", "https://api.congress.gov and House and Senate committee hearing records", "https://www.reginfo.gov (OIRA EO 12866 meetings), https://www.regulations.gov (sampled), Biden-era WH visitor logs", "House and Senate financial disclosures, travel and CODEL reports", "X posts through the 2026-11-22 run; Instagram batches through 2026-11-22"]}>
      <TableOfContents items={[{ label: "Summary", id: "summary" }, { label: "Influence map", id: "map" }, { label: "Layout and dates", id: "method" }, { label: "Drawn vs indexed", id: "drawn" }, { label: "Headline findings by layer", id: "find" }, { label: "Cross-layer scores", id: "scores" }, { label: "Top entities", id: "top" }, { label: "Lobbyist rankings", id: "lrank" }, { label: "Member rankings", id: "mrank" }, { label: "Client rankings", id: "krank" }, { label: "Money by party", id: "party" }, { label: "Sources, gaps and caveats", id: "caveats" }]} />
      <Section heading="Summary" id="summary">
        <Metrics metrics={[
          { value: "21,408", label: "Lobbyists", detail: "LD-2 2023Q1–2026Q3 plus LD-203-only filers" },
          { value: "539", label: "Members of Congress", detail: "Current, incl. delegates" },
          { value: "297,355", label: "LD-2 reports", detail: "24,204 clients; 82,676 name bills" },
          { value: "$139.34M", label: "Scored direct lobbyist money", detail: "Plus $88.74M to committees, $25.20M indirect" },
          { value: "$1.99B", label: "IEs targeting current members", detail: "Of $7.70B non-excluded IE spending" },
          { value: "8,858", label: "Ex-staffer lobbying pairs", detail: "2,445 confirmed by two sources" },
          { value: "17,641", label: "FARA contact or mention rows", detail: "From 3,062 supplemental statements" },
          { value: `${nDrawn} / ${NODES.length}`, label: "Entities drawn / indexed", detail: `${EDGES.length.toLocaleString("en-US")} edges drawn in 46 types` },
        ]} />
        <Callout lead="Takeaway">Adding the new layers reshuffles the top. On the cross-layer DC score, former senator John Breaux (Crossroads Strategies) ranks first although he is #761 on money alone, because of $4.17M in attributed LD-2 lobbying, 51 clients, 136 bills and his former-member status. Sen. John Cornyn and Rep. French Hill have the most exposure across layers, and trade associations (API, NAR, the American Chemistry Council) top the client ranking. Foreign outreach is broad but shallow: the Korean and Kazakh embassies' FARA reports mention more than 490 members each.</Callout>
      </Section>
      <Section heading="Influence map" id="map">
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "flex-end" }}>
          <div style={{ minWidth: 200, flex: "1 1 200px" }}><Input label="Search any entity (drawn or indexed)" value={q} onChange={(v: string) => setQ(v)} placeholder="e.g. Breaux, Cornyn, Fairshake, Qatar" /></div>
          <div style={{ minWidth: 130 }}><Select label="Member party" value={mParty} onChange={(v: string) => setMParty(v)} options={[{ value: "all", label: "All" }, { value: "R", label: "Republican" }, { value: "D", label: "Democrat" }, { value: "I", label: "Independent" }]} /></div>
          <div style={{ minWidth: 130 }}><Select label="Lobbyist lean" value={lean} onChange={(v: string) => setLean(v)} options={[{ value: "all", label: "All" }, { value: "R", label: "Republican" }, { value: "D", label: "Democrat" }, { value: "M", label: "Mixed" }, { value: "U", label: "Unknown" }]} /></div>
          <div style={{ width: 140 }}><Input label="Min $ per money edge" type="number" value={minUsd} onChange={(v: string) => setMinUsd(v)} /></div>
          <div style={{ width: 140 }}><Input label="Min lobbyist DC score" type="number" value={minScore} onChange={(v: string) => setMinScore(v)} /></div>
          <div style={{ minWidth: 150 }}><Select label="Size nodes by" value={by} onChange={(v: string) => setBy(v)} options={[{ value: "money", label: "Money involved" }, { value: "dc", label: "Cross-layer score" }]} /></div>
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "center" }}>
          <Segmented value={conf} onChange={(v: string) => setConf(v)} options={[{ value: "0", label: "High confidence" }, { value: "1", label: "+ Medium" }, { value: "2", label: "+ Low" }]} />
          <Button label="All families" onClick={() => preset(null)} />
          <Button label="Money" onClick={() => preset([0])} />
          <Button label="Lobbying + revolving" onClick={() => preset([1, 2])} />
          <Button label="Foreign" onClick={() => preset([3])} />
          <Button label="Outside money" onClick={() => preset([4])} />
          <Button label="Zoom in" onClick={() => zoomBy(0.7)} />
          <Button label="Zoom out" onClick={() => zoomBy(1 / 0.7)} />
          <Button label="Reset view" onClick={() => { setView(FULL); setSels([]); }} />
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "flex-end" }}>
          <div style={{ minWidth: 170 }}><Select label="Time window (ties and money)" value={wp} onChange={(v: string) => setPreset(v)} options={[{ value: "all", label: "All time" }, { value: "c24", label: "2024 cycle (2023–24)" }, { value: "c26", label: "2026 cycle (2025–26)" }, { value: "y23", label: "2023" }, { value: "y24", label: "2024" }, { value: "y25", label: "2025" }, { value: "y26", label: "2026" }, { value: "custom", label: "Custom months" }]} /></div>
          <div style={{ minWidth: 120 }}><Select label="From" value={wFrom} onChange={(v: string) => { setWp("custom"); setWFrom(v); if (MONTHS.indexOf(v) > MONTHS.indexOf(wTo)) setWTo(v); }} options={MONTHS} /></div>
          <div style={{ minWidth: 120 }}><Select label="To" value={wTo} onChange={(v: string) => { setWp("custom"); setWTo(v); if (MONTHS.indexOf(v) < MONTHS.indexOf(wFrom)) setWFrom(v); }} options={MONTHS} /></div>
          <span style={{ color: theme.text.secondary, fontSize: 13, flex: "1 1 260px" }}>{allTime ? "All dated and undated ties are shown." : `Money and dated ties count only what falls in ${winLabel}; undated ties stay and are marked Undated.`}</span>
        </div>
        {matches.length > 0 ? (
          <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
            <Text>{`${allMatches.length} ${allMatches.length === 1 ? "entity matches" : "entities match"} “${q.trim()}”${allMatches.length > matches.length ? `; the first ${matches.length} are listed` : ""}. Switch on as many as you like to map their ties together.`}</Text>
            <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 18px" }}>{matches.map((n: Nd) => <Toggle key={n.i} label={`${n.name} · ${KIND[n.k]}${n.d ? "" : n.px ? " · indexed" : " · indexed, no ties"}`} value={isSel.has(n.i)} onChange={(v: boolean) => { setHl("all"); setSels(v ? (sels.indexOf(n.i) >= 0 ? sels : sels.concat([n.i])) : sels.filter((s: number) => s !== n.i)); }} />)}</div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
              <Button label={matches.length === allMatches.length ? `Select all ${matches.length} matches` : `Select all ${matches.length} listed matches`} onClick={selectAll} />
              <Button label="Show selection on map" variant="primary" onClick={() => { fitSel(); setQ(""); scrollMap(); }} />
              <Button label="Close results" onClick={() => setQ("")} />
            </div>
          </div>
        ) : null}
        {sels.length > 0 ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "flex-end" }}>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "center", flex: "1 1 320px" }}>
              <span style={{ color: theme.text.secondary, fontSize: 13 }}>{`Selected (${sels.length})`}</span>
              {sels.map((s: number, k: number) => <span key={s} style={{ display: "inline-flex", alignItems: "center", gap: 2, border: `1.5px solid ${theme.text.primary}`, borderRadius: 9999, padding: "2px 2px 2px 10px", fontSize: 13, color: theme.text.primary }}>{`${multi ? `${k + 1} · ` : ""}${NODES[s].name}`}<span role="button" aria-label={`Remove ${NODES[s].name}`} title="Remove" onClick={() => toggleSel(s)} style={{ cursor: "pointer", padding: "0 8px", color: theme.text.secondary }}>×</span></span>)}
            </div>
            {multi ? <div style={{ minWidth: 190 }}><Select label="Highlight ties of" value={hl} onChange={(v: string) => setHl(v)} options={[{ value: "all", label: "All selections" }, { value: "shared", label: "Shared neighbours only" }].concat(sels.map((s: number, k: number) => ({ value: String(k), label: `${k + 1} · ${NODES[s].name}` })))} /></div> : null}
            <Toggle label="Show lower-confidence ties of the selection" value={lowSel} onChange={(v: boolean) => setLowSel(v)} />
            <Button label="Fit selection" onClick={fitSel} />
            <Button label="Clear selection" onClick={() => setSels([])} />
          </div>
        ) : null}
        {sels.length > 0 ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: "10px 32px", alignItems: "flex-end", padding: "14px 18px", border: `1px solid ${theme.border.default}`, borderRadius: 12 }}>
            <div style={{ minWidth: 220 }}>
              <div style={{ fontSize: theme.font.metric.fontSize, lineHeight: theme.font.metric.lineHeight, fontWeight: 600, color: theme.text.primary }}>{usd(moneyOf(selTies))}</div>
              <div style={{ fontSize: 13, color: theme.text.secondary }}>{`Money in the selection's ties, ${winLabel}${multi ? ", each tie counted once" : ""}`}</div>
            </div>
            {multi ? sels.map((s: number, k: number) => <div key={s} style={{ minWidth: 150 }}><div style={{ fontSize: 17, lineHeight: "24px", fontWeight: 600, color: theme.text.primary }}>{usd(moneyOf(tiesOf(s)))}</div><div style={{ fontSize: 13, color: theme.text.secondary }}>{`${k + 1} · ${NODES[s].name}`}</div></div>) : null}
            <div style={{ flex: "1 1 260px", fontSize: 13, color: theme.text.secondary }}>{`${multi ? "Each figure per selection includes ties between selected entities, so the figures can add up to more than the total. " : ""}${selTies.length} ties drawn${nBelow ? `, ${nBelow} of them below the confidence filter (dashed, faded)` : ""}. Money by confidence: high ${usd(confMoney[0])}, medium ${usd(confMoney[1])}, low ${usd(confMoney[2])}.${undatedMoney > 0 ? ` ${usd(undatedMoney)} in undated money ties (holdings) is left out of this window.` : ""}${hidWin ? ` ${hidWin} ties fall outside the window.` : ""}`}</div>
          </div>
        ) : null}
        {sels.length > 0 && selTies.length === 0 ? (
          <Callout lead="No ties to draw">{selAll.length === 0 ? `The map data has no ties for ${sels.length === 1 ? "this entity" : "these entities"} (an indexed entity without capped ties). The full totals are in the panel below.` : `${sels.length === 1 ? "This entity has" : "These entities have"} ${selAll.length} ties in the map data: ${hidWin} fall outside ${winLabel}, and the other ${selAll.length - hidWin} are hidden by the layer, tie-type, minimum-$ or party filters${lowSel ? "" : " or the confidence filter"}.`}</Callout>
        ) : null}
        {sels.length > 0 && selTies.length === 0 && selAll.length > 0 ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
            {!allTime ? <Button label="Show all time" variant="primary" onClick={() => setPreset("all")} /> : null}
            <Button label="All families and types" onClick={() => { preset(null); setTyOn(TY.map(() => true)); setMinUsd("0"); }} />
            {!lowSel ? <Button label="Show lower-confidence ties" onClick={() => setLowSel(true)} /> : null}
          </div>
        ) : null}
        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 18px" }}>
          {FAM.map((f: string, j: number) => <div key={f} style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>{swatch(FAM_COL[j], "", "l")}<Toggle label={`${f} (${famCount[j]})`} value={famOn[j]} onChange={(v: boolean) => setFamOn(famOn.map((x: boolean, k: number) => (k === j ? v : x)))} /></div>)}
          <Toggle label="Edit single layers" value={detail} onChange={(v: boolean) => setDetail(v)} />
        </div>
        {detail ? <div style={{ display: "flex", flexWrap: "wrap", gap: "4px 16px" }}>{TY.map((t: string[], j: number) => <Toggle key={t[0]} label={`${FAM[TFAM[j]]}: ${t[0]} (${tyCount[j]})`} value={tyOn[j]} onChange={(v: boolean) => setTyOn(tyOn.map((x: boolean, k: number) => (k === j ? v : x)))} />)}</div> : null}
        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 16px" }}>
          <span style={{ color: theme.text.secondary, fontSize: 13 }}>People, filled by party:</span>
          {swatch(PARTY_COL.R, "Republican", "c")}{swatch(PARTY_COL.D, "Democrat", "c")}{swatch(PARTY_COL.I, "Independent", "c")}{swatch(PARTY_COL.M, "Mixed lean", "c")}{swatch(PARTY_COL.U, "Unknown lean", "c")}
          {swatch(theme.text.tertiary, "Lobbyist", "c")}{swatch(theme.text.tertiary, "Member", "s")}
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 20px" }}>
          <span style={{ color: theme.text.secondary, fontSize: 13 }}>Each layer family has one colour for its ties and its entities:</span>
          {LEG.map((g: [number, [string, string][]]) => <span key={g[0]} style={{ display: "inline-flex", alignItems: "center", gap: 6, flexWrap: "wrap" }}>{swatch(FAM_COL[g[0]], `${FAM[g[0]]}${g[1].length ? "" : " (ties only)"}`, "l")}{g[1].map((x: [string, string]) => swatch(FAM_COL[g[0]], x[1], x[0]))}</span>)}
        </div>
        <NetworkSvg view={view} setView={setView} edges={drawEdges} shown={shown} sels={sels} lit={lit} hi={hiE} below={below} ev={ev} owner={owner} onSelect={pick} by={by} theme={theme} />
        <Text>{`Showing ${shown.length} nodes and ${visEdges.length} of ${EDGES.length} edges. Democrats sit in the left bubble and Republicans in the right, with independents, mixed-lean and non-partisan entities in the middle band (see How the map is laid out and dated); node size is money involved. Ties and entities share one colour per layer family, and people are filled by party; solid lines are high confidence, long dashes medium, short dashes low. When entities are selected their ties are drawn bold above everything else; ties below the confidence filter are drawn faded with even dashes. Click a node for its sphere; shift, Ctrl or ⌘ + click adds or removes it from a multiple selection (or switch on several search results). Selected entities get a solid ring and a number, neighbours carry the numbers of the selections they tie to, and neighbours shared by two or more selections get a dashed ring and ◆. Drag to pan, and pinch or Ctrl/⌘ + scroll to zoom. The default shows high-confidence ties only, so medium-only layers (caucuses, foreign principal → registrant, org testimony) appear when you choose + Medium, and White House visitor matches only at + Low.`}</Text>
        {selN ? (
          <Section heading={`Sphere: ${selN.name} (${KIND[selN.k]})`}>
            {selN.d ? null : <Callout lead="Indexed only">{XEDGES.some((e: Ed) => e.s === selN.i || e.t === selN.i) ? "This entity is not part of the default map. While it is selected it is drawn in its place in the layout with its capped ties; the totals below come from the full dataset and are all-time." : "This entity has no ties in the map data. It is shown in its place in the layout while selected; the totals below come from the full dataset and are all-time."}</Callout>}
            <Properties items={props(selN)} />
            {FAM.map((f: string, j: number) => {
              const fe = ties.filter((e: Ed) => TFAM[e.ty] === j).sort((a: Ed, b: Ed) => a.c - b.c || b.v - a.v);
              if (fe.length === 0) return null;
              return (
                <Section key={f} heading={`${f}: ${fe.length} ties, ${winLabel}`}>
                  <Table columns={["Connected to", "Kind", "Party or lean", "Tie", "Value", "Confidence", "Dates"]} align={["start", "start", "start", "start", "end", "start", "start"]}
                    rows={fe.slice(0, 40).map((e: Ed) => { const o = NODES[e.s === sel ? e.t : e.s]; return [nameCell(o), KIND[o.k], LEAN[o.p] || "", (e.s === sel ? "" : "← ") + TY[e.ty][0], fmtE(e), CONF[e.c], dateNote(e)]; })} />
                </Section>
              );
            })}
            <Text>{`Drawn ties are capped per entity (see Drawn vs indexed). Tie values are for ${winLabel}; the property totals above are complete and all-time.`}</Text>
          </Section>
        ) : null}
        {multi ? (
          <Section heading={`Combined sphere: ${sels.length} selected entities`}>
            <Text>{`${selTies.length} distinct ties link the selection to ${owner.size} other entities; ${sharedIds.length} of them are shared by two or more selections, and ${between.length} ties run between selected entities. ${selAll.length - selTies.length > 0 ? `${selAll.length - selTies.length} more ties are hidden by the current layer, confidence, dollar or party filters.` : "No ties are hidden by the current filters."} Money totals add the dollar value of money ties only, and the combined row counts each tie once.`}</Text>
            <Table columns={["#", "Selection", "Kind", "Ties", "Neighbours", "Shared neighbours", "Money in ties"]} align={["start", "start", "start", "end", "end", "end", "end"]} rows={sumRows.concat([combRow])} />
            {sharedRows.length > 0 ? (
              <Section heading={`Shared neighbours: ${sharedIds.length}`}>
                <Table columns={["Neighbour", "Kind", "Party or lean", "Tied to selections", "Ties", "Money"]} align={["start", "start", "start", "start", "end", "end"]} rows={sharedRows} />
              </Section>
            ) : null}
            {sels.map((s: number, k: number) => {
              const st = tiesOf(s).sort((a: Ed, b: Ed) => TFAM[a.ty] - TFAM[b.ty] || a.c - b.c || b.v - a.v);
              if (st.length === 0) return null;
              return (
                <Section key={s} heading={`${k + 1} · ${NODES[s].name}: ${st.length} ties, ${usd(moneyOf(st))} in money ties`}>
                  <Table columns={["Connected to", "Kind", "Layer", "Tie", "Value", "Confidence", "Dates", "Also tied to"]} align={["start", "start", "start", "start", "end", "start", "start", "start"]}
                    rows={st.slice(0, 60).map((e: Ed) => { const o = NODES[e.s === s ? e.t : e.s]; const also = isSel.has(o.i) ? `Selection ${sels.indexOf(o.i) + 1}` : (owner.get(o.i) || []).filter((x: number) => x !== k).map((x: number) => String(x + 1)).join(", "); return [nameCell(o), KIND[o.k], FAM[TFAM[e.ty]], (e.s === s ? "" : "← ") + TY[e.ty][0], fmtE(e), CONF[e.c], dateNote(e), also]; })} />
                </Section>
              );
            })}
          </Section>
        ) : null}
      </Section>
      <Section heading="How the map is laid out and dated" id="method">
        <Text>{`Layout. Democratic entities form the left bubble (${clsCount.d}), Republican entities the right bubble (${clsCount.r}), and independents, mixed-lean and non-partisan entities sit in the middle band (${clsCount.x}). Positions are precomputed and deterministic, with no randomness.`}</Text>
        <BulletList items={[
          "Party: members and lobbyists use their recorded party or contribution lean; PACs, super PACs and bills use their recorded lean. Everything else is placed by its ties: lean = (R − D) / (R + D) over ties to Republican and Democratic people, with money ties weighted by log10 of the dollars, other ties weighted 1, and IE opposition counted for the other party. It needs at least 2 weighted units; +0.33 or more goes to the Republican bubble, −0.33 or less to the Democratic bubble, and the rest, plus entities with no derivable lean, to the middle band.",
          "Centre: inside each bubble, entities are ordered by their number of ties to other entities in the same bubble and laid on a sunflower spiral, so the most connected sit at the centre and distance grows with the square root of the rank. Weaker partisans are shifted up to 35 units toward the middle. A collision pass keeps drawn nodes from overlapping.",
          "Size: money involved, on a log scale from $1,000 to the largest entity. Lobbyists: LD-2 income plus contributions to members, PACs, JFCs and super PACs. Members: lobbyist money including indirect, IEs for and against, FARA-reported contributions. Clients: LD-2 spend plus super PAC giving. Super PACs: IE spending plus receipts from drawn entities. PACs: money from lobbyists. Others: the sum of their money ties. Sizes are all-time and do not change with the time window.",
        ]} />
        <Text>Time window. Each tie keeps its monthly amounts or counts from the source records, so a window adds up only what is dated inside it. Ties dated by a span (a registration or a first-to-last appearance) are kept when the span overlaps the window. Undated ties stay on the map and are marked Undated in the tables; undated money ties (member holdings, an upper bound) are left out of window money totals except for All time.</Text>
        <Table columns={["Ties", "Dated by", "How the window applies"]} rows={DATING} />
      </Section>
      <Section heading="Drawn vs indexed" id="drawn" caption={`Indexed entities can be searched and opened in the sphere panel with full totals. Every entity has a place in the partisan layout; indexed ones are drawn only while selected. ${nPlaced} of the ${nIdx} indexed entities have ties in the map data (capped at 6 per tie type); the other ${nIdx - nPlaced} have none.`}>
        <Grid columns={2}>
          <Table columns={["Kind", "Drawn", "Indexed only", "Total"]} align={["start", "end", "end", "end"]} rows={kindRows} />
          <Table columns={["Family", "Edges drawn by type", "Total"]} align={["start", "start", "end"]} rows={famRows} />
        </Grid>
        <Text>Drawn core: 257 lobbyists (top 150 by DC score, top 20 by money score, Jeffrey Miller, and every lobbyist with an accepted X tie), 308 members (top 280 by exposure plus every member with an X tie), the top 90 clients by client score, and the PACs, super PACs, nonprofits, foreign principals, registrants, agencies, committees, top 30 bills and top 8 caucuses those ties reach. Indexed only: the other 231 members, lobbyists ranked up to 220 on DC score and clients up to rank 130.</Text>
        <Text>Weak edges are trimmed. Per lobbyist: top 3 direct gifts of $2,000 or more, top 2 PAC-indirect ($250+), top JFC ($1,000+) and top committee ($500+), top 2 clients, top 3 ex-staff ties. Per client: top member whose bills it lobbied, top agency, top OIRA agency, top docket, top committee testified to. Per IE spender, the 5 biggest targets; per registrant, 6 members contacted and 4 contributions; per travel sponsor, 5 members; per member, top 2 traded and top held lobbying companies. Cosponsorship shows the 50 strongest cross-party and 50 same-party pairs, CODELs the top 50 pairs.</Text>
      </Section>
      <Section heading="Headline findings by layer" id="find">
        <Rows rows={[
          { lead: "Lobbying", title: "297,355 LD-2 reports from 24,204 clients; 82,676 (28%) name bills", detail: "The U.S. Chamber of Commerce reports the most in-house spend ($265.65M). Rep. Jodey Arrington's sponsored bills were lobbied by 2,773 clients, then Reps. Tom Cole (1,623) and Mike Rogers (1,541)." },
          { lead: "Revolving door", title: "8,858 lobbyist–member former-staff pairs (5,140 lobbyists, 476 current members)", detail: "2,445 pairs are confirmed by two sources. Most ex-staff lobbying (high + medium): Schumer 33 + 23, McConnell 31 + 19, Collins 25 + 20, Cornyn 25 + 18. 263 former members lobby, 97 at high confidence." },
          { lead: "Foreign", title: "3,062 FARA statements, 17,641 contact or mention rows", detail: "The Embassy of the Republic of Korea's filings mention 515 current members and Kazakhstan's 493, mostly through Brownstein Hyatt (516 members). FARA-reported contributions: 11,147 totalling $13.5M linked to 675 members. Most-mentioned members: Cruz (48 high), Joe Wilson (46), Meeks (45)." },
          { lead: "Outside money", title: "$7.70B of IEs; $1.99B targeted current members ($0.90B 2024, $1.09B 2026)", detail: "Sen. Jon Husted drew the most: $129.7M opposing, $67.8M supporting; then Bernie Moreno ($85.5M opposing, $58.8M supporting). Biggest spenders: WinSenate $294M, HMP (House Majority PAC) $227M, Defend American Jobs $121M, AFP Action $82M." },
          { lead: "Super PACs", title: "1,282 lobbyists gave $4.69M to super PACs ($3.53M high confidence)", detail: "Organisations that hire lobbyists gave $1.20B, led by Coinbase to Fairshake ($68.5M in 2024)." },
          { lead: "Dark money", title: "1,463 Form 990s parsed; $34.2B in unflagged grants", detail: "Future Forward USA Action passed $266M to Future Forward PAC and Stand Together Chamber $121M to AFP. Largest 527s: DGA $389M, RGA $315M. Donor names on 990s are redacted." },
          { lead: "Boards", title: "198 public companies, 2,212 board seats, 216 interlocking directors", detail: "6 former members sit on boards; no current lobbyists matched." },
          { lead: "Legislative", title: "7,217 hearings with 22,423 witness rows, 1,153 of them lobbyists", detail: "3,895 committee roster edges and 115,313 member cosponsorship pairs." },
          { lead: "Executive", title: "3,277 OIRA meetings; 56,396 sampled regulations.gov comments on 83 dockets", detail: "6,856 White House visitor-log name matches are kept at low confidence only." },
          { lead: "Ethics", title: "20,151 stock transactions and 1,941 holding edges to lobbying companies", detail: "Rep. Josh Gottheimer made 796 transactions in companies that lobby, Sen. Tommy Tuberville 483. 4,427 sponsored-travel edges: Congressional Institute paid for 1,181 trips; 6,105 of 7,193 trips were by staff. Speaker Mike Johnson took the most member trips (134)." },
          { lead: "Caucus and CODEL", title: "1,402 caucus memberships; 2,952 House and 149 Senate CODEL pairs", detail: "Caucus data is medium confidence." },
          { lead: "Social", title: "X through the Nov 22 run: 147 rows, 134 weighted, 114 pairs", detail: "97 lobbyists and 78 members; coverage 4,135 of 20,225 queued lobbyists (20.4%). Instagram: 13 member tags from @miller_strategies." },
        ]} />
      </Section>
      <Section heading="Cross-layer scores" id="scores" caption="Each part is the percentile among entities with a positive value (ties averaged, zero scores 0). Score = 100 × Σ weight × percentile. Money scores are kept and shown beside it.">
        <Grid columns={3}>
          <Table columns={["Lobbyist DC score", "Weight"]} align={["start", "end"]} rows={[["Money (direct + PAC score)", ".35"], ["LD-2 attributed $", ".15"], ["Bills lobbied", ".10"], ["Revolving door (ex-staff high + ½ medium, +3 if former member)", ".10"], ["Clients", ".05"], ["OIRA meetings (high)", ".05"], ["Super PAC $ (high + medium)", ".05"], ["FARA agent registrations", ".05"], ["X weight", ".05"], ["Testimony (high)", ".025"], ["990 officer or board", ".025"]]} />
          <Table columns={["Member exposure", "Weight"]} align={["start", "end"]} rows={[["Lobbyist $ incl. indirect", ".30"], ["IEs supporting + opposing", ".15"], ["Ex-staff lobbying (high + ½ medium)", ".15"], ["Clients lobbying their sponsored bills", ".15"], ["FARA registrants (high + ½ medium)", ".10"], ["Sponsored trips", ".05"], ["Lobbying companies traded or held", ".05"], ["X ties", ".05"]]} />
          <Table columns={["Client score", "Weight"]} align={["start", "end"]} rows={[["LD-2 spend", ".40"], ["Members sponsoring lobbied bills", ".15"], ["Super PAC $", ".15"], ["OIRA meetings", ".10"], ["Witness appearances", ".05"], ["Sponsored travel", ".05"], ["Members trading or holding", ".05"], ["Bills lobbied", ".05"]]} />
        </Grid>
      </Section>
      <Section heading="Top entities" id="top">
        <Grid columns={2}>
          <Section heading="Lobbyists by DC score"><Table columns={["Lobbyist", "Firm", "DC", "Money (rank)"]} align={["start", "start", "end", "end"]} rows={top("L", (n: Nd) => n.sc, 10).map((n: Nd) => [nameCell(n), n.sub, n.sc.toFixed(1), `${(mv(n, 1) / 10).toFixed(1)} (#${mv(n, 2)})`])} /></Section>
          <Section heading="Members by exposure"><Table columns={["Member", "Seat", "Exposure", "Lobbyist $"]} align={["start", "start", "end", "end"]} rows={top("M", (n: Nd) => n.sc, 10).map((n: Nd) => [nameCell(n), `${n.p} · ${n.sub}`, n.sc.toFixed(1), usdM(memLob(n))])} /></Section>
          <Section heading="Clients by client score"><Table columns={["Client", "Score", "LD-2 $"]} align={["start", "end", "end"]} rows={top("K", (n: Nd) => n.sc, 10).map((n: Nd) => [nameCell(n), n.sc.toFixed(1), usdM(mv(n, 1) * 1000)])} /></Section>
          <Section heading="IE spenders on the map"><Bars bars={top("S", (n: Nd) => mv(n, 0), 10).map((n: Nd) => ({ label: n.name, value: mv(n, 0), display: usdM(mv(n, 0) * 1000), meta: LEAN[n.p] }))} /></Section>
          <Section heading="Foreign principals by members in contact reports"><Bars bars={top("F", (n: Nd) => mv(n, 0), 10).map((n: Nd) => ({ label: n.name, value: mv(n, 0), display: String(mv(n, 0)), meta: n.sub }))} /></Section>
          <Section heading="Members by lobbyist $ incl. indirect"><Bars bars={top("M", memLob, 10).map((n: Nd) => ({ label: n.name, value: memLob(n), display: usdM(memLob(n)), meta: `${n.p} · ${n.sub}` }))} /></Section>
        </Grid>
      </Section>
      <Section heading="Lobbyist rankings" id="lrank" caption="All drawn and indexed lobbyists. Ex-staff and FARA columns are high/medium.">
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "center" }}>
          <Segmented value={lSort} onChange={(v: string) => setLSort(v)} options={[{ value: "dc", label: "DC score" }, { value: "money", label: "Direct + PAC" }, { value: "d", label: "Direct only" }, { value: "ld2", label: "LD-2 $" }, { value: "usd", label: "$ to members" }, { value: "rev", label: "Ex-staff" }, { value: "x", label: "X" }]} />
          <Toggle label={`Show all ${LOBS.length}`} value={lAll} onChange={(v: boolean) => setLAll(v)} />
        </div>
        <Table columns={["#", "Lobbyist", "Firm", "Lean", "DC (rank)", "D+PAC (rank)", "Direct", "LD-2 $", "$ to members", "Clients", "Bills", "Ex-staff", "FARA", "OIRA", "X", "Map"]} align={["end", "start", "start", "start", "end", "end", "end", "end", "end", "end", "end", "end", "end", "end", "end", "start"]} rows={lRows} />
      </Section>
      <Section heading="Member rankings" id="mrank" caption="All 539 members; rank is by exposure score. Ex-staff and FARA columns are high/medium.">
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "center" }}>
          <Segmented value={mSort} onChange={(v: string) => setMSort(v)} options={[{ value: "exp", label: "Exposure" }, { value: "lob", label: "Lobbyist $" }, { value: "ie", label: "IEs" }, { value: "staff", label: "Ex-staff" }, { value: "fara", label: "FARA" }, { value: "trips", label: "Trips" }, { value: "trade", label: "Trades" }]} />
          <Toggle label="Show all 539" value={mAll} onChange={(v: boolean) => setMAll(v)} />
        </div>
        <Table columns={["Rank", "Member", "Party", "Seat", "Exposure", "Lobbyist $", "IE for", "IE against", "Ex-staff", "Clients on bills", "FARA", "Trips", "Trades", "X", "Map"]} align={["end", "start", "start", "start", "end", "end", "end", "end", "end", "end", "end", "end", "end", "end", "start"]} rows={mRows} />
      </Section>
      <Section heading="Client rankings" id="krank" caption="Clients and companies that hire lobbyists. Trade/hold counts members.">
        <Toggle label={`Show all ${CLIS.length}`} value={kAll} onChange={(v: boolean) => setKAll(v)} />
        <Table columns={["Rank", "Client", "Score", "LD-2 $", "Bills", "Sponsors", "Super PAC $", "OIRA", "Witness", "Travel", "Trade/hold", "Map"]} align={["end", "start", "end", "end", "end", "end", "end", "end", "end", "end", "end", "start"]} rows={kRows} />
      </Section>
      <Section heading="Money by party" id="party" caption="$ millions, unchanged money layers (built 2026-11-18). Committee money is grouped by committee lean.">
        <ColumnSeries labels={["Direct (scored)", "To committees", "PAC indirect", "JFC indirect", "Form 3L bundling"]} series={[{ name: "Republican", values: [84.09, 39.33, 9.84, 5.93, 0.30] }, { name: "Democrat", values: [55.00, 27.86, 6.24, 3.13, 23.03] }, { name: "Other", values: [0.25, 21.55, 0.06, 0.0, 0.0] }]} format={(v: number) => "$" + v.toFixed(2) + "M"} />
      </Section>
      <Section heading="Sources, gaps and caveats" id="caveats">
        <Rows rows={[
          { lead: "White House", title: "The current administration does not publish visitor logs", detail: "Only Biden-era logs exist; the 6,856 kept rows are name matches, low-confidence leads only, shown at + Low." },
          { lead: "Regulations.gov", title: "Comments are sampled", detail: "56,396 comments from 83 dockets, not the full record." },
          { lead: "Unavailable", title: "OpenSecrets, FollowTheMoney and Political Party Time could not be used; LegiStorm is paywalled", detail: "Fundraiser invitations and state money are not covered, and staff histories come from LD-2 covered positions and public bios." },
          { lead: "990s", title: "Donor names are redacted", detail: "Dark-money flows are traced only from grantor to grantee and Schedule C. The 87 990 officer rows that match former members (78 people, such as DeMint, Meadows and Zeldin) are about 75–80% precise and medium confidence; former members are not member nodes, so they are not drawn." },
          { lead: "FARA", title: "Counts are mentions, not meetings", detail: "A supplemental statement listing a member's office is a reported contact or outreach. Embassy outreach lists of hundreds of members are mass mailings." },
          { lead: "Holdings", title: "Sen. Jim Justice's Blackstone holding was a false match and is excluded", detail: "The asset is Blackstone Energy LLC (coal mining, Roanoke, Va.), not Blackstone Group; there was no Blackstone trade." },
          { lead: "Bills", title: "97% of LD-2 bill references use an inferred Congress", detail: "Bill edges are drawn only where the bill is found in Congress.gov bill status." },
          { lead: "Money", title: "PAC and JFC flows are pro rata estimates", detail: "Each contribution counts up to $7,000; LD-2 income is split equally among a filing's lobbyists; in-house figures are whole-organisation spend." },
          { lead: "Matching", title: "Names plus employer, registrant or caption evidence; no facial recognition", detail: "Organisations are matched by normalised name across LD-2, FEC, OIRA, 990 and disclosure files, so some related entities are merged or split." },
          { lead: "Dates", title: "Data as of November 22, 2026", detail: "LDA filings 2023Q1–2026Q3; FEC files dated 2026-11-15 to 11-18; new layers pulled 2026-11-22; X through the 2026-11-22 run; map rebuilt 2026-11-22." },
        ]} />
      </Section>
    </Page>
  );
}
