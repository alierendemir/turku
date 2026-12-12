# Türkü Defteri geliştirme planı

Sürüm 1.0 (22 Kasım 2026): 640 kayıt. Vikikaynak'tan Tunceli, Erzincan, Sivas, Malatya ve Elazığ türküleri, Karacaoğlan türküleri, Pir Sultan Abdal, Kul Himmet, Hatayi, Virani, Kaygusuz Abdal, Muhyiddin Abdal, Yemini ve Yunus Emre deyişleri. Dertli Divani, Erdal Erzincan, Musa Eroğlu, Ahmet Aslan, Yılmaz Çelik, Metin Kemal Kahraman, Taylan Yıldız, Aynur Doğan ve Özgür Polat kayıtları YouTube bağlantısıyla. Repertuvar (yıldız), notlar, kendi türkünü ekleme, yedekleme, ekranı açık tutma, yazı boyutu ve 19 düzenli bağlama akort aleti.

Sürüm 1.1 (22 Kasım 2026): 711 kayıt. Merdan Güzelgün, Hüseyin Korkankorkmaz, Cengiz Özkan, Arif Sağ, Tolga Sağ, Muharrem Temiz, Sabahat Akkiraz, Canan Çal, Erol Parlak, Ali Ekber Çiçek, Hasret Gültekin, Muhlis Akarsu, Mikail Aslan, Grup Abdal, Gani Pekşen, Özlem Özdil, Ender Balkır, Mustafa Özarslan, Erdem Şimşek, Aşık Mahzuni Şerif ve Aşık Daimi kayıtları eklendi. Ulaş Özdemir ve İsmail Özden için doğrulanabilir bir video bulunamadı, sonraki haftalarda yeniden aranacak.

Sürüm 1.2: Android ve iPhone için İndir düğmesi ve kurulum penceresi. Güncellemeler haftalık yapılmaz, istendiğinde yapılır.

Sıradakiler:
- Ulaş Özdemir ve İsmail Özden kayıtlarını bul.
- Sonraki güncellemede 5–10 yeni YouTube eşleştirmesi (`araclar/linkler.py`) ve yeni bağlantı kayıtları (`baglanti.py`).
- Vikikaynak'ta Bingöl, Erzurum, Kars, Kahramanmaraş ve Adıyaman türkü kategorilerinin eklenmesi.
- Hatayi ve Kul Himmet için Vikikaynak dışında kamu malı kaynak taraması.

Sürüm 1.3 (22 Kasım 2026): Uygulama alierendemir/turku deposuna taşındı. Yeni adres https://alierendemir.github.io/turku/ . Kendi simgesi ve adıyla kurulur.

Sürüm 1.4 (23 Kasım 2026): 1042 kayıt. Vikikaynak'ın Şah Hatayi deyişleri ve gazelleri, Kul Himmet deyişleri ve Nefesler kategorileri eklendi. Sadettin Nüzhet Ergun'un Hatayi Divanı ve Bektaşi Şairleri ve Nefesleri derlemelerinden aktarılan metinler de alındı. Şah Hatayi 80, Pir Sultan Abdal 53, Kul Himmet 42 ve Yunus Emre 82 kayıtla temsil ediliyor. Yeni tür: Şiir ve gazel. Merdan Güzelgün ve Cengiz Özkan için yeni YouTube kayıtları eklendi.

Sıradakiler (1.4 sonrası):
- Pir Sultan Abdal için Vikikaynak dışında kamu malı bir kaynak bul (örneğin 1950 öncesi basılmış ve telifi düşmüş derlemeler). Günümüz derlemeleri (Öztelli, Aslanoğlu) telifli olabilir.
- Dertli Divani'nin sözleri telifli, yalnızca bağlantı eklenir.

Sürüm 1.5 (11 Aralık 2026): Bakım sürümü. Arama metni her kayıt için bir kez hazırlanıyor, bu sayede telefonda yazarken liste daha hızlı tepki veriyor. Bir türküden listeye dönünce kaldığın yer korunuyor. Bozuk bir bağlantı açıldığında uygulama artık takılı kalmıyor. iPhone'da akort aletinin ses bağlamı düğmeye dokunulduğu anda açılıyor. Ekran okuyucular için yıldız düğmeleri türkünün adını söylüyor, sayfa başlığı ve odak her sayfada güncelleniyor. Maskable simge çevrimdışı önbelleğe eklendi.

Sürüm 1.6 (11 Aralık 2026): Bir türkünün sözlerini sola kaydırınca rastgele bir türkü açılıyor. Sağa kaydırınca bu yolla açılan bir önceki türküye dönülüyor. Sözlerin altındaki "Rastgele bir türkü aç" düğmesi aynı işi görüyor. Rastgele seçim yalnızca sözü uygulamada bulunan kayıtlar arasından yapılıyor. Tam ekran kipi türküden türküye geçerken düğmesiyle birlikte korunuyor.

Sürüm 1.7 (12 Aralık 2026): 1203 kayıt. Vikikaynak'tan 161 yeni türkü sözü eklendi: Erzurum 89, Kars 41, Kahramanmaraş 16, Adıyaman 14 ve Bingöl 1. Bingöl kategorisinde Vikikaynak'ta yalnızca iki sayfa var, biri daha önce eklenmişti. İlk iki dizesi ve ozanı var olan bir kayıtla aynı olan sayfalar eklenmedi, var olan kayıtlar değiştirilmedi. Sümmani'nin üç şiiri kamu malı olduğu için alındı. Söz sahibinin telif durumu doğrulanamayan "Hoş Gelişler Ola Kahraman Enver Paşa" dışarıda bırakıldı. Pir Sultan Abdal için Vikikaynak dışında erişilebilir ve telifi düşmüş bir derleme bulunamadı, bu madde sıradakilerde kalıyor.

İleride:
- Google Play için TWA paketi (Bubblewrap ya da PWABuilder) ve `app/.well-known/assetlinks.json`.
