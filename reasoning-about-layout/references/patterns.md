# CoS Layout Patterns (1280 & 320)

Every plan uses the exact legend from `../SKILL.md`. All spacing values come from the scale (`4, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 640, 768`) or computed widths.

---

## 1. Navigation Bar

Density: `normal`

### 1280
```text
S1 TREE
header > ( inner > ( logo | ( links > 4x( link ) | cta ) ) )

S2 GAPS
header p(16,80) ^2 > ( logo |<>| ( links > 4x( link ) |24| ) |24| cta )

S3 LADDER
header padY 16 < link-link 24 = links-cta 24 < header padX 80 OK (single row bar)

S4 BOXES
inner = 1280 - 2*80 = 1120 OK

S5 ALIGN
logo =CY= links =CY= cta

S6 REFLOW
@<768 : collapse links + cta into menu_btn (48x48 >= 44 target)

S7 DEPTH
page ^0 ; header ^2 (sticky bar)
```

### 320
```text
S2 GAPS
header p(12,16) ^2 > ( logo |<>| menu_btn )

S4 BOXES
inner = 320 - 2*16 = 288 OK

S5 ALIGN
logo =CY= menu_btn
```

---

## 2. Hero Section

Density: `normal`

### 1280
```text
S1 TREE
section > ( copy > ( h1 / lead / actions > ( cta_primary | cta_secondary ) ) | media )

S2 GAPS
section p(96,80) > ( copy w<=512 |64| media w=fill )
copy > ( h1 /24/ lead /32/ actions > ( cta_primary |16| cta_secondary ) )

S3 LADDER
cta-cta 16 < h1-lead 24 < lead-actions 32 < copy-media 64 < section padY 96 OK

S4 BOXES
inner = 1280 - 2*80 = 1120
media = 1120 - 512 - 64 = 544 OK

S5 ALIGN
copy =T= media ; h1 =L= lead =L= cta_primary ; cta_primary =CY= cta_secondary

S6 REFLOW
@<960 : stack vertically (copy / media)

S7 DEPTH
page ^0 ; media ^1
```

### 320
```text
S2 GAPS
section p(48,16) > ( copy w<=288 /32/ media w<=288 )
copy > ( h1 /16/ lead /24/ actions > ( cta_primary /12/ cta_secondary ) )

S3 LADDER
cta-cta 12 < h1-lead 16 < lead-actions 24 < copy-media 32 < section padY 48 OK

S4 BOXES
inner = 320 - 2*16 = 288 OK

S5 ALIGN
h1 =L= lead =L= cta_primary =L= cta_secondary =L= media
```

---

## 3. Card Grid

Density: `normal`

### 1280
```text
S1 TREE
section > ( head > ( h2 / lead ) / grid > 3x( card > ( icon / text > ( title / body ) / link ) ) )

S2 GAPS
section p(96,80) > ( head w<=640 /48/ grid )
head > ( h2 /16/ lead )
grid > 3x( card ) |32|
card p24 ^1 > ( icon /16/ text > ( title /8/ body ) /24/ link )

S3 LADDER
title-body 8 < icon-text 16 < text-link 24 <= card pad 24 < card-card 32 < head-grid 48 < section padY 96 OK

S4 BOXES
inner = 1280 - 2*80 = 1120
card = (1120 - 2*32) / 3 = 352
text = 352 - 2*24 = 304 OK

S5 ALIGN
h2 =L= lead =L= card[0] ; icon =L= title =L= link ; links =B= across cards

S6 REFLOW
min card = 240 + 48 = 288 ; 3 cols need 3*288 + 2*32 = 928
@<928 : 1 column

S7 DEPTH
page ^0 ; card ^1
```

### 320
```text
S2 GAPS
section p(64,16) > ( head /32/ grid > 3x( card ) /24/ )
card p24 ^1 > ( icon /16/ text > ( title /8/ body ) /24/ link )

S4 BOXES
inner = 320 - 2*16 = 288
card = 288 ; text = 288 - 2*24 = 240 OK
```

---

## 4. Settings Form

Density: `normal`

### 1280
```text
S1 TREE
page > ( form > ( header / fields > 3x( field > ( label / input ) ) / actions > ( cancel | submit ) ) )

S2 GAPS
page p(64,80) > ( form w<=512 p32 ^1 )
form > ( header /24/ fields /24/ actions )
fields > 3x( field > ( label /8/ input ) ) /16/
actions > ( cancel |12| submit )

S3 LADDER
label-input 8 < cancel-submit 12 < field-field 16 < header-fields 24 < form pad 32 < page padY 64 OK

S4 BOXES
page inner = 1280 - 2*80 = 1120
form inner = 512 - 2*32 = 448 OK

S5 ALIGN
header =L= label =L= input ; submit =R= form inner ; cancel =CY= submit

S6 REFLOW
@<576 : form fills inner width, actions stack

S7 DEPTH
page ^0 ; form ^1
```

### 320
```text
S2 GAPS
page p(32,16) > ( form w<=288 p24 ^1 )
form > ( header /24/ fields /24/ actions )
fields > 3x( field > ( label /8/ input ) ) /16/
actions > ( submit /12/ cancel )

S3 LADDER
label-input 8 < submit-cancel 12 < field-field 16 < header-fields 24 <= form pad 24 < page padY 32 OK

S4 BOXES
page inner = 320 - 2*16 = 288
form inner = 288 - 2*24 = 240 OK
```

---

## 5. Sidebar App Shell

Density: `normal`

### 1280
```text
S1 TREE
app > ( sidebar > ( brand / nav > 5x( nav_item ) ) | main > ( topbar / content ) )

S2 GAPS
app > ( sidebar w=256 p16 |24| main w=fill p32 )
sidebar > ( brand /24/ nav > 5x( nav_item ) /8/ )
main > ( topbar /24/ content )

S3 LADDER
nav-item 8 < sidebar pad 16 < brand-nav 24 = sidebar-main 24 < main pad 32 OK

S4 BOXES
main = 1280 - 256 - 24 = 1000
main inner = 1000 - 2*32 = 936
sidebar inner = 256 - 2*16 = 224 OK

S5 ALIGN
sidebar =T= main ; brand =L= nav_item ; topbar =L= content

S6 REFLOW
@<768 : sidebar moves to drawer ^3 ; topbar renders menu_btn

S7 DEPTH
page ^0 ; sidebar ^1 ; drawer ^3
```

### 320
```text
S2 GAPS
app > ( topbar p(12,16) ^2 /16/ main p16 )

S4 BOXES
main inner = 320 - 2*16 = 288 OK

S5 ALIGN
topbar =L= main
```

---

## 6. Dashboard

Density: `dense` (tiers shifted down one step)

### 1280
```text
S1 TREE
shell > ( sidebar | main > ( header / kpis > 4x( kpi > ( label / value ) ) / table_card > ( table_wrap ) ) )

S2 GAPS
shell > ( sidebar w=256 p16 |16| main w=fill p24 )
main > ( header /16/ kpis /24/ table_card p16 ^1 )
kpis > 4x( kpi p16 ^1 > ( label /4/ value ) ) |12|

S3 LADDER
label-value 4 < kpi-kpi 12 < kpi pad 16 = header-kpis 16 < kpis-table 24 <= main pad 24 OK

S4 BOXES
main = 1280 - 256 - 16 = 1008
main inner = 1008 - 2*24 = 960
kpi = (960 - 3*12) / 4 = 231
kpi inner = 231 - 2*16 = 199 OK

S5 ALIGN
header =L= kpi[0] =L= table_card ; kpi =T= across row ; numeric table cols =R=

S6 REFLOW
min kpi = 160 + 32 = 192 ; 4 cols need 4*192 + 3*12 = 804
@<804 : 2 cols ; @<480 : 1 col ; table_wrap allows horizontal scroll (2D data exception)

S7 DEPTH
page ^0 ; kpi ^1 ; table_card ^1 ; drawer ^3
```

### 320
```text
S2 GAPS
shell > ( topbar p(12,16) ^2 /16/ main p16 )
main > ( header /16/ kpis > 4x( kpi p16 ^1 ) /12/ /24/ table_card p16 ^1 )

S4 BOXES
main inner = 320 - 2*16 = 288
kpi = 288 ; kpi inner = 288 - 2*16 = 256 OK
```

---

## 7. Pricing Section

Density: `normal`

### 1280
```text
S1 TREE
section > ( head > ( h2 / lead ) / grid > 3x( tier > ( name / price_row > ( amount | unit ) / list > 5x( item > ( check | label ) ) / cta ) ) )

S2 GAPS
section p(96,80) > ( head w<=640 /48/ grid > 3x( tier ) |32| )
head > ( h2 /16/ lead )
tier p32 ^1 > ( name /12/ price_row /24/ list /32/ cta )
list > 5x( item > ( check |8| label ) ) /12/

S3 LADDER
check-label 8 < name-price 12 = item-item 12 < price-list 24 < list-cta 32 <= tier pad 32 <= tier-tier 32 < head-grid 48 < section padY 96 OK

S4 BOXES
inner = 1280 - 2*80 = 1120
tier = (1120 - 2*32) / 3 = 352
tier inner = 352 - 2*32 = 288 OK

S5 ALIGN
h2 =L= lead =L= tier[0] ; amount =base= unit ; name =L= price_row =L= list =L= cta ; ctas =B= across tiers

S6 REFLOW
min tier = 224 + 64 = 288 ; 3 cols need 3*288 + 2*32 = 928
@<928 : 1 column

S7 DEPTH
page ^0 ; tier ^1 ; featured tier ^2
```

### 320
```text
S2 GAPS
section p(64,16) > ( head /32/ grid > 3x( tier ) /24/ )
tier p24 ^1 > ( name /12/ price_row /16/ list /24/ cta )

S4 BOXES
inner = 320 - 2*16 = 288
tier = 288 ; tier inner = 288 - 2*24 = 240 OK
```

---

## 8. Modal Dialog

Density: `normal`

### 1280
```text
S1 TREE
backdrop > ( dialog > ( header > ( title | close_btn ) / body / footer > ( cancel | confirm ) ) )

S2 GAPS
backdrop ^2 p24 > ( dialog ^3 w<=512 p24 > ( header /16/ body /24/ footer ) )
header > ( title |<>| close_btn )
footer > ( cancel |12| confirm )

S3 LADDER
cancel-confirm 12 < header-body 16 < body-footer 24 <= dialog pad 24 OK

S4 BOXES
dialog inner = 512 - 2*24 = 464 OK

S5 ALIGN
title =CY= close_btn ; header =L= body =L= footer ; confirm =R= dialog inner

S6 REFLOW
@<560 : dialog fills backdrop inner width

S7 DEPTH
page ^0 ; backdrop ^2 ; dialog ^3
```

### 320
```text
S2 GAPS
backdrop ^2 p16 > ( dialog ^3 w<=288 p16 > ( header /16/ body /24/ footer ) )
footer > ( confirm /12/ cancel )

S4 BOXES
backdrop inner = 320 - 2*16 = 288
dialog inner = 288 - 2*16 = 256 OK
```
