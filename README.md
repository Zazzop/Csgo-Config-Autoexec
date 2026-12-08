# Zazzop CS2 Competitive Config

Eski CS:GO autoexec'imin Counter-Strike 2 uyarlaması. HLTV 2025 ilk 10 oyuncusunun nişangah ve viewmodel ayarlarını tek tuşla yükler.

## Kurulum

### 1. Dosyaları indir
Bu sayfada **Code > Download ZIP** ile indir ve ZIP'i aç.

### 2. cfg klasörünü bul
Steam'de **Counter-Strike 2 > sağ tık > Yönet > Yerel dosyalara göz at**, sonra `game\csgo\cfg` klasörüne gir. Genelde yol şudur:

```
C:\Program Files (x86)\Steam\steamapps\common\Counter-Strike Global Offensive\game\csgo\cfg
```

### 3. Kopyala
> Klasörde zaten bir `autoexec.cfg` varsa önce adını `autoexec_yedek.cfg` yap.

İndirdiğin tüm `.cfg` dosyalarını bu klasöre kopyala.

### 4. Başlatma seçeneğini ekle
Steam'de **Counter-Strike 2 > sağ tık > Özellikler > Başlatma Seçenekleri**:

```
-console -novid +exec autoexec.cfg
```

### 5. Kontrol et
Oyunu aç, konsolu `~` (Türkçe klavyede `"`) tuşuyla aç. `Zazzop CS2 autoexec loaded` yazısını görmelisin. Görmüyorsan konsola `exec autoexec` yaz.

Konsol açılmıyorsa: **Ayarlar > Oyun > Geliştirici Konsolunu Etkinleştir: Evet**.

## Tuşlar

### Nişangah ve viewmodel

| Tuş | Sıra | Oyuncu | Takım | Paylaşım kodu |
|-----|------|--------|-------|---------------|
| F1 | - | Zazzop (benim) | - | - |
| F2 | 1 | ZywOo | Vitality | `CS8OnDnEM6wxb399PxBaMStOMrBFfwGz3yicDNDndzZowM` |
| F3 | 2 | donk | Spirit | `CSaTx2C7rk3mOaxNSNh9JCskMX8vAD6rEaEUnC83qusjsb` |
| F4 | 3 | ropz | Vitality | `CSUxjvBKxbaTKG5sfdufqzDvzeAiaTuveQmT6XFOvWmvAc` |
| F5 | 4 | m0NESY | Falcons | `CSAEKdatyxyWi78fN5TjTKEMyJ3P59VHNqrVAW7yuKT4PF` |
| F6 | 5 | sh1ro | Spirit | `CSBxKrcaLUVjhUmOKLuKNiNL9ZnKVo475iaKFOGKEDDO3Z` |
| F7 | 6 | molodoy | FURIA | `CSh6cDwObZ4jahyG8EJtLvFxpLssOsqXkt4KnrpqoGCySZ` |
| F8 | 7 | flameZ | Vitality | `CSCTWJSVydL9ecJ292AFNuNd7tj4qfJTDzV34iQqryCjhj` |
| F9 | 8 | frozen | FaZe | - |
| F10 | 9 | KSCERATO | FURIA | `CSpKpvH5JUnPNt2xCxniRnQhkVQTGnrJSpcBbemTVzZYqk` |
| F11 | 10 | Spinx | MOUZ | `CSqvLJtn4UrvzStpGJP9PjwVCYhsA44tkbwDWbeiLZKGhF` |

Sadece nişangahı almak istersen kodu **Ayarlar > Oyun > Nişangah** bölümünden içe aktarabilirsin.

### Oyun tuşları

| Tuş | İşlev |
|-----|-------|
| Tekerlek aşağı | Zıpla |
| Tekerlek yukarı | Önceki silah |
| Mouse4 | El değiştir |
| Mouse5 | Flash bombası |
| V | Sesli konuşma |
| H | Oyun sesini değiştir |
| K / L / O / P | Viewmodel hazır ayarları |

## Kendine göre değiştirme

`autoexec.cfg` dosyasını Not Defteri ile aç. En sık değiştirilenler:

| Satır | Anlamı |
|-------|--------|
| `sensitivity 2.0` | Mouse hassasiyeti |
| `fps_max 300` | FPS sınırı (`0` = sınırsız) |
| `volume 0.5` | Oyun sesi |
| `bind "mouse5" "slot7"` | Tuş ataması |

Kendi nişangahın `my_crosshair.cfg` dosyasında. Kaydettikten sonra konsola `exec autoexec` yazman yeterli.

## Önerilen ayarlar (elle yapılır)

- **Görüntü:** 1024x768 (4:3), en yüksek yenileme hızı, V-Sync kapalı
- **Mouse:** 400 DPI, 1000 Hz, Windows işaretçi hızı 6/11

## Sorun giderme

| Sorun | Çözüm |
|-------|-------|
| Ayarlar yüklenmiyor | Dosya adının `autoexec.cfg.txt` olmadığından ve `game\csgo\cfg` içinde olduğundan emin ol |
| `Unknown command` yazıyor | CS2 güncellemesiyle komut kaldırılmış olabilir, o satırı sil |
| F tuşları çalışmıyor | Dizüstünde `Fn` ile birlikte dene |

## Bilgiler hakkında

- Sıralama: [HLTV Top 20 players of 2025](https://www.hltv.org/news/43492/top-20-players-of-2025-introduction)
- Oyuncu ayarları: [TinyBoost](https://tinyboost.app/configs/players) ve [ProSettings](https://prosettings.net/), 8 Aralık 2026 tarihli. Oyuncular ayarlarını sık değiştirir.
- Kaynakların ayrıştığı durumlar ilgili `pro_*.cfg` dosyasının başında not edildi.
- Nişangah komutları Eylül 2026 sistemine göredir ve üçüncü taraf rehberlerden derlenmiştir. Config henüz oyun içinde test edilmedi.

## CS:GO sürümünden farklar

- Jumpthrow bind'i kaldırıldı: CS2 resmi sunucularda zıplama ve atışı birleştiren bind'leri yok sayıyor.
- Hareket tuşlarından `r_cleardecals` çıkarıldı.
- CS2'de çalışmayan ağ (`cl_interp`, `cl_updaterate`, `cl_cmdrate`), silah sallanması ve `cl_righthand` komutları silindi.
- `config.cfg` ve `video.txt` CS:GO dosyaları olduğu için kaldırıldı.
- CS2 için doğrulanamayan veya önemsiz bazı eski satırlar çıkarıldı.
