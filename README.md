# BMC KİRPİ II 4x4 – 1:50 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. BMC, SSB, MSB, Türk Silahlı Kuvvetleri veya başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve görsellerden çıkarılmıştır; teknik referans olarak kullanılmamalıdır.

BMC **KİRPİ II 4x4** zırhlı personel taşıyıcısının yalnız dış görünüşünü gösteren durağan sergi maketi.

Henüz basılıp denenmedi.

![3/4 görünüm](render_34.png)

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

0,4 mm uç, 0,12 mm katman, 3 duvar, %15 dolgu, destek yok. Her parça A1 mini ve Ender-3 V3 SE tablasına düz sığar.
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

![montaj kesitleri](render_montaj.png)

## Montaj sırası

Yapıştırılacaklar: D kama, teker, stepne, namlu ve kule pimleri. Kule D pimle oturduğu için dönmez, yapıştırılmazsa düşebilir. Stand yapıştırılmaz, araç yuvalara yalnız oturur.

1. D kamayı alt şaseye takın, üst gövdeyi üstüne oturtun. Kamanın düz yüzü tek yönü bırakır.
2. Dört tekeri dingillere takın, D düzlüğü üstte kalır.
3. Stepneyi sağ arka yuvaya takın.
4. Namluyu kuleye (pimin eğik yüzü yukarı ve namlu ağzındaki çıkıntı tarafına bakar, yalnız bu yönde girer), kuleyi tavandaki D pime oturtun.
5. Maketi standdaki teker yuvalarına oturtun.

![parçalar](render_parcalar.png)

## Dış ayrıntılar

- Ön: iki parçalı eğik ön cam ve tel kafesi, yatay çıtalı ızgara, iki yanda üçer far kutusu, tampon, tamburu görünen vinç ve kanca, kaput çubukları.
- Yanlar: kapı camı ve dörder küçük panjurlu pencere, altlarında atış deliği kapakları, kapı olukları, menteşe ve kollar, üç basamak, aynalar, solda uzun boru, iki yangın söndürücü (sağdaki yatık), sağ kaput yanında dikey siyah panjur, KİRPİ II yazısı.
- Arka: kapı ve menteşeleri, havalandırma ızgarası, çapraz yarıklı iki kutu, stop lambaları, stepne vinci, çeki donanımı.
- Tavan: silah istasyonu, açık kapak siperi, ızgaralı kutu, kaçış kapakları, iki projektör, iki anten, kaldırma mapaları.
- Tekerler: V dizili sırt blokları, on delikli jant.

| ![ön yakın plan](render_detay_on.png) | ![yan yakın plan](render_detay_yan.png) |
|---|---|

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
