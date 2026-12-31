[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

![montaj kesitleri](render_montaj.png)

![parçalar](render_parcalar.png)

| ![ön yakın plan](render_detay_on.png) | ![yan yakın plan](render_detay_yan.png) |
|---|---|

<a id="english"></a>

# BMC KİRPİ II 4x4 – 1:50 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is an unofficial hobby model. It is not connected with BMC, SSB, MSB, the Turkish Armed Forces or any other organisation.
> Dimensions and details were taken from public pages and images; do not use it as a technical reference.

A static display model showing only the exterior of the BMC **KİRPİ II 4x4** armoured personnel carrier.

It has not been printed or tried yet.

## Source for it being in service

- [C4Defence, 21 September 2020: Kirpi-II deliveries continue](https://www.c4defence.com/en/ssb-kirpi-ii-delivery-continues)
- [TurDef, January 2025: delivery of Kirpi II with Tuna engine](https://turdef.com/article/bmc-delivers-kirpi-ii-4x4-mrap-with-indigenous-tuna-engine)

## Size (1:50)

Length, width and height are from the KİRPİ II 4x4 tab of the [BMC technical specifications page](https://www.bmc.com.tr/en/defense-industry/kirpi/technical-specifications).

| | Real | Model |
|---|---|---|
| Length | 7425 mm | hull about 147 mm; the spare wheel sticks out 8 mm at the back, total 154.8 |
| Width | 2880 mm | 57.6 mm (fenders); 66.3 with spare wheel and mirrors |
| Height | 2900 mm | roof 58.4–60 mm; 75 mm with weapon station |

Wheelbase (92.9 mm, about 4.6 m), wheel diameter (24.8 mm) and the positions of windows, doors and roof items were scaled from the side, front and rear images in the BMC gallery. Stand 168 x 75 mm.

## Parts

| STL | Part | Qty | Print orientation | Colour |
|---|---|---|---|---|
| `1_alt_sase` | lower chassis, fenders, steps | 1 | **upside down**, flat top face on the bed | sand, camouflage |
| `2_ust_govde` | cab, hood, roof | 1 | underside on the bed | sand, camouflage, windows dark |
| `3_teker_5adet` | wheel (4 road wheels + spare) | **5** | outer face on the bed, pin up | tyre black, rim sand |
| `4_kule` | remote weapon station | 1 | base on the bed | sand |
| `5_namlu` | barrel | 1 | lying down | black |
| `6_kama` | D-section key between lower chassis and upper body | 1 | flat face on the bed | not visible |
| `7_stand` | stand | 1 | underside on the bed | anthracite, lettering white |

## Printing

0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill, supports on only for `1_alt_sase`, `2_ust_govde`, `3_teker_5adet`, off for all other parts ([BASKI.md](BASKI.md)). Every part fits flat on the A1 mini and Ender-3 V3 SE beds.
The window mesh and louvre slats are 0.45–0.5 mm; print the outer wall slowly (20–30 mm/s). The antennas and the rods at the tip of the hood are 1.1 mm in diameter and may break during cleanup.
The barrel is very small (1.4 x 1.4 x 15.4 mm); add a brim or use a 1.4 mm square rod instead (file its end to fit the chamfered socket).
`renksiz_STL` is for single-colour printing. The camouflage is only in the `renkli_OBJ` and `renkli_GLB` files. Sand sRGB 200/150/90, green 75/91/56; patch shapes were taken from the BMC side image.

## Joints

Clearance is 0.13 mm on each side, mouths are chamfered.

| Joint | Pin | Insertion | Thinnest wall |
|---|---|---|---|
| Lower chassis – upper body | separate D key | 4.2 mm in each half | over 8 mm |
| Wheel – axle (4) | D, 1.15 mm off the wheel axis | 4.5 mm | 0.6 mm at the mouth, 0.7 mm inside |
| Spare – upper body | D, same as the wheel pin | 4.5 mm | over 0.6 mm |
| Weapon station – upper body | D | 4.5 mm | over 0.8 mm |
| Barrel – weapon station | upright trapezoid (bottom 2.0, top 0.4, height 1.4 mm) | 3.8 mm | 0.6 mm at the mouth, 0.8 mm inside, over 6 mm at the bottom |

## Assembly order

Glue: D key, wheel, spare, barrel and weapon station pins. The weapon station sits on a D pin so it does not rotate, and may fall off if not glued. The stand is not glued; the vehicle just sits in the sockets.

1. Fit the D key into the lower chassis and seat the upper body on it. The flat of the key allows one orientation only.
2. Fit the four wheels on the axles; the D flat stays on top.
3. Fit the spare into the right rear socket.
4. Seat the barrel in the weapon station (the sloped face of the pin faces up and toward the lug at the muzzle; it fits this way only), and the weapon station on the D pin on the roof.
5. Seat the model in the wheel sockets on the stand.

## Exterior details

- Front: two-piece sloped windscreen and wire mesh, horizontal slat grille, three headlight boxes on each side, bumper, winch with visible drum and hook, hood rods.
- Sides: door window and four small louvred windows each, firing port covers below them, door grooves, hinges and handles, three steps, mirrors, a long pipe on the left, two fire extinguishers (the right one lying), vertical black louvre beside the right of the hood, KİRPİ II lettering.
- Rear: door and hinges, ventilation grille, two boxes with diagonal slots, tail lights, spare wheel winch, towing hardware.
- Roof: weapon station, open hatch shield, box with grille, escape hatches, two spotlights, two antennas, lifting eyes.
- Wheels: V-pattern tread blocks, ten-hole rim.

## Uncertainties

- No top-down photo was found. The widths and left-right positions of roof parts were estimated from 3/4 images, and the roof camouflage is close to invented.
- The side layout was scaled from an image of a Kirpi II with an antenna mast (electronic jammer). That mast and the equipment on it were not added, as they are an optional kit.
- The spare wheel is covered on some vehicles and open on others; it was modelled open.
- The underside, suspension and drivetrain are simplified; there are no axles or steering arms.
- Camouflage borders do not match the real pattern exactly and vary between vehicles.
- The windscreen mesh and grille slats are sparser and thicker than real, for printing.
- The KİRPİ II lettering is 2.4 mm high and 11.3 mm long (8% of the length). In reality it is about 4%; it was not made smaller so that the letter strokes stay 0.4 mm.
- Deliberately left out: company logo, cables, tow rope, tyre sidewall lettering.

## Files and regenerating

`kirpi_2.py` (manifold3d, numpy, fontTools; Arial Bold from Windows for lettering) produces the STLs; `kirpi_2_blender.py` produces the colour models, the `kirpi_2.blend` file and the renders. `ortak.py` holds the joint, lettering, stand and export helpers.

```
python kirpi_2.py
blender --background --factory-startup --python kirpi_2_blender.py -- .
```

## Photo sources

Used for reference only, not in the folder:

- [BMC Kirpi gallery](https://www.bmc.com.tr/en/defense-industry/kirpi/gallery): side, front, rear and 3/4 images
- [Commons: Vatan Avenue parade, 29 October 2023](https://commons.wikimedia.org/wiki/File:BMC_Kirpi_II,_Vatan_Caddesi_100._Y%C4%B1l_Kutlamalar%C4%B1.jpg)
- [Commons: KirpiII.jpg, IDEF ambulance version](https://commons.wikimedia.org/wiki/File:KirpiII.jpg)
- [Commons: BMC Kirpi II UA.jpg](https://commons.wikimedia.org/wiki/File:BMC_Kirpi_II_UA.jpg)

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# BMC KİRPİ II 4x4 – 1:50 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. BMC, SSB, MSB, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve görsellerden çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

BMC **KİRPİ II 4x4** zırhlı personel taşıyıcısının yalnız dış görünüşünü gösteren durağan sergi maketi.

Henüz basılıp denenmedi.

## Hizmette olduğunun kaynağı

- [C4Defence, 21 Eylül 2020: Kirpi-II teslimatı sürüyor](https://www.c4defence.com/en/ssb-kirpi-ii-delivery-continues)
- [TurDef, Ocak 2025: Tuna motorlu Kirpi II teslimatı](https://turdef.com/article/bmc-delivers-kirpi-ii-4x4-mrap-with-indigenous-tuna-engine)

## Ölçüler (1:50)

Boy, en ve yükseklik [BMC teknik özellikler sayfasındaki](https://www.bmc.com.tr/en/defense-industry/kirpi/technical-specifications) KİRPİ II 4x4 sekmesinden.

| | Gerçek | Maket |
|---|---|---|
| Boy | 7425 mm | gövde yaklaşık 147 mm; stepne arkadan 8 mm taşar, toplam 154,8 |
| En | 2880 mm | 57,6 mm (çamurluklar); stepne ve aynalarla 66,3 |
| Yükseklik | 2900 mm | tavan 58,4–60 mm; silah istasyonuyla 75 mm |

Dingil aralığı (92,9 mm, yaklaşık 4,6 m), teker çapı (24,8 mm), cam, kapı ve tavan yerleri BMC galerisindeki yan, ön ve arka görsellerden oranlanmıştır. Stand 168 x 75 mm.

## Parçalar

| STL | Parça | Adet | Baskı yönü | Renk |
|---|---|---|---|---|
| `1_alt_sase` | alt şase, çamurluklar, basamaklar | 1 | **ters**, üst düz yüzü tablada | kum, kamuflaj |
| `2_ust_govde` | kabin, kaput, tavan | 1 | alt yüzü tablada | kum, kamuflaj, camlar koyu |
| `3_teker_5adet` | teker (4 yol tekeri + stepne) | **5** | dış yüzü tablada, pim yukarı | lastik siyah, jant kum |
| `4_kule` | uzaktan komutalı silah istasyonu | 1 | tabanı tablada | kum |
| `5_namlu` | namlu | 1 | yatık | siyah |
| `6_kama` | alt şase ile üst gövde arasındaki D kesitli kama | 1 | düz yüzü tablada | görünmez |
| `7_stand` | stand | 1 | alt yüzü tablada | antrasit, yazı beyaz |

## Baskı

0,4 mm uç, 0,12 mm katman, 3 duvar, %15 dolgu, destek yalnız `1_alt_sase`, `2_ust_govde`, `3_teker_5adet` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)). Her parça A1 mini ve Ender-3 V3 SE tablasına düz sığar.
Cam kafesi ve panjur çıtaları 0,45–0,5 mm'dir; dış duvarı yavaş (20–30 mm/s) basın. Antenler ve kaput ucundaki çubuklar 1,1 mm çapındadır, temizlerken kırılabilir.
Namlu çok küçüktür (1,4 x 1,4 x 15,4 mm), kenarlık ekleyin ya da yerine 1,4 mm kare çubuk kullanın (ucunu pah yuvasına girecek şekilde törpüleyin).
`renksiz_STL` tek renk baskı içindir. Kamuflaj yalnız `renkli_OBJ` ve `renkli_GLB` dosyalarındadır. Kum sRGB 200/150/90, yeşil 75/91/56; leke biçimleri BMC yan görselinden alındı.

## Geçmeler

Her yanda boşluk 0,13 mm, ağızlar pahlı.

| Birleşme | Pim | Giriş | En ince cidar |
|---|---|---|---|
| Alt şase – üst gövde | ayrı D kama | her yarıda 4,2 mm | 8 mm üstü |
| Teker – dingil (4 adet) | D, teker ekseninden 1,15 mm kaçık | 4,5 mm | ağızda 0,6 mm, içeride 0,7 mm |
| Stepne – üst gövde | D, teker pimiyle aynı | 4,5 mm | 0,6 mm üstü |
| Kule – üst gövde | D | 4,5 mm | 0,8 mm üstü |
| Namlu – kule | dik yamuk (alt 2,0, üst 0,4, yükseklik 1,4 mm) | 3,8 mm | ağızda 0,6 mm, içeride 0,8 mm, dip 6 mm üstü |

## Montaj sırası

Yapıştırılacaklar: D kama, teker, stepne, namlu ve kule pimleri. Kule D pimle oturduğu için dönmez, yapıştırılmazsa düşebilir. Stand yapıştırılmaz, araç yuvalara yalnız oturur.

1. D kamayı alt şaseye takın, üst gövdeyi üstüne oturtun. Kamanın düz yüzü tek yönü bırakır.
2. Dört tekeri dingillere takın, D düzlüğü üstte kalır.
3. Stepneyi sağ arka yuvaya takın.
4. Namluyu kuleye (pimin eğik yüzü yukarı ve namlu ağzındaki çıkıntı tarafına bakar, yalnız bu yönde girer), kuleyi tavandaki D pime oturtun.
5. Maketi standdaki teker yuvalarına oturtun.

## Dış ayrıntılar

- Ön: iki parçalı eğik ön cam ve tel kafesi, yatay çıtalı ızgara, iki yanda üçer far kutusu, tampon, tamburu görünen vinç ve kanca, kaput çubukları.
- Yanlar: kapı camı ve dörder küçük panjurlu pencere, altlarında atış deliği kapakları, kapı olukları, menteşe ve kollar, üç basamak, aynalar, solda uzun boru, iki yangın söndürücü (sağdaki yatık), sağ kaput yanında dikey siyah panjur, KİRPİ II yazısı.
- Arka: kapı ve menteşeleri, havalandırma ızgarası, çapraz yarıklı iki kutu, stop lambaları, stepne vinci, çeki donanımı.
- Tavan: silah istasyonu, açık kapak siperi, ızgaralı kutu, kaçış kapakları, iki projektör, iki anten, kaldırma mapaları.
- Tekerler: V dizili sırt blokları, on delikli jant.

## Emin olunmayanlar

- Üstten çekilmiş fotoğraf bulunamadı. Tavandaki parçaların genişliği ve sol-sağ konumu 3/4 görsellerden tahmin edildi, tavan kamuflajı uydurmaya yakındır.
- Yan yerleşim, anten mastlı (elektronik karıştırıcılı) bir Kirpi II görselinden oranlandı. O mast ve üstündeki donanım isteğe bağlı kit olduğu için konmadı.
- Stepne bazı araçlarda örtülü, bazılarında açıktır; açık modellendi.
- Alt yüz, süspansiyon ve aktarma organları sadeleştirildi; aks ve direksiyon kolları yoktur.
- Kamuflaj sınırları gerçek desenle birebir değildir ve araçtan araca değişir.
- Ön cam kafesi ve ızgara çıtaları baskı için gerçeğinden seyrek ve kalındır.
- KİRPİ II yazısı 2,4 mm yüksek ve 11,3 mm uzundur (boyun %8'i). Gerçekte yaklaşık %4'tür; 0,4 mm harf çizgisi için daha küçültülmedi.
- Bilerek konmayanlar: firma logosu, kablolar, çeki halatı, lastik yanağı yazıları.

## Dosyalar ve yeniden üretme

`kirpi_2.py` (manifold3d, numpy, fontTools; yazı için Windows'taki Arial Bold) STL'leri, `kirpi_2_blender.py` renkli modelleri, `kirpi_2.blend` dosyasını ve renderları üretir. `ortak.py` geçme, yazı, stand ve dışa aktarma yardımcılarıdır.

```
python kirpi_2.py
blender --background --factory-startup --python kirpi_2_blender.py -- .
```

## Fotoğraf kaynakları

Yalnız bakmak için kullanıldı, klasörde yoktur:

- [BMC Kirpi galerisi](https://www.bmc.com.tr/en/defense-industry/kirpi/gallery): yan, ön, arka ve 3/4 görseller
- [Commons: Vatan Caddesi geçidi, 29 Ekim 2023](https://commons.wikimedia.org/wiki/File:BMC_Kirpi_II,_Vatan_Caddesi_100._Y%C4%B1l_Kutlamalar%C4%B1.jpg)
- [Commons: KirpiII.jpg, IDEF ambulans sürümü](https://commons.wikimedia.org/wiki/File:KirpiII.jpg)
- [Commons: BMC Kirpi II UA.jpg](https://commons.wikimedia.org/wiki/File:BMC_Kirpi_II_UA.jpg)

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).
