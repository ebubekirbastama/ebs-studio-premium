# EBS Premium Creative Suite v15 🎬

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web%20API-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-Video%20Engine-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![HTML](https://img.shields.io/badge/HTML5-Frontend-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/docs/Web/HTML)
[![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/docs/Web/JavaScript)
[![License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](LICENSE)

> **EBS Premium Creative Suite**, yerel video dosyalarına görsel logo ve dinamik metin katmanları yerleştirerek FFmpeg ile yeni bir MP4 çıktı üretmek için hazırlanmış Python/Flask + HTML/JavaScript tabanlı bir video işleme arayüzüdür.

## 📌 Proje Hakkında

Bu proje iki parçalı bir yapıya sahiptir:

- **Frontend:** `index.html` içinde çalışan Tailwind CSS tabanlı arayüz; video önizleme, logo seçimi, metin düzenleme, sürükleme, logo yeniden boyutlandırma ve render durumunu gösterir.
- **Backend:** `app.py` içinde çalışan Flask uygulaması; yerel dosya seçimi için Tkinter dialoglarını açar, FFmpeg komutunu oluşturur, render işlemini ayrı bir thread üzerinde çalıştırır ve `/status` ile ilerleme bilgisini sunar.

Kaynak kodu incelendiğinde mevcut sürümün özellikle **Windows + yerel FFmpeg** kullanımına göre tasarlandığı görülmektedir. `app.py` içindeki `FFMPEG_EXE` değeri Windows'taki FFmpeg çalıştırılabilir dosyasına işaret etmektedir.

## ✨ Mevcut Özellikler

- 🎬 MP4 video dosyası seçme
- 🖼️ PNG/JPG/WEBP logo seçme arayüzü
- 📝 Dinamik metin ekleme
- 🎨 Metin rengi seçme
- 🔠 Metin boyutu ayarlama
- 🖱️ Logo ve metni önizleme üzerinde sürükleme
- ↔️ Logo boyutunu sürükleyerek değiştirme
- 📐 Önizleme koordinatlarını video çözünürlüğüne ölçekleme
- ⚙️ FFmpeg `filter_complex` ile logo ve metin katmanlarını işleme
- 🎞️ H.264 (`libx264`) MP4 çıktı üretme
- 📊 Render ilerlemesini yüzde olarak izleme
- 🧾 FFmpeg çıktısını arayüzde gösterme
- ⏹️ Devam eden render işlemini durdurma isteği gönderme

## 🧰 Teknoloji Kartları

| Teknoloji | Rol |
|---|---|
| 🐍 **Python** | Backend ve yerel uygulama kontrolü |
| 🌶️ **Flask** | HTTP API ve render endpoint'leri |
| 🖼️ **Tkinter** | Yerel dosya seçim dialogları |
| 🎞️ **FFmpeg** | Video işleme ve encode motoru |
| 🌐 **HTML5** | Kullanıcı arayüzü |
| ⚡ **JavaScript** | UI etkileşimi ve API haberleşmesi |
| 🎨 **Tailwind CSS** | Arayüz stilleri |
| 🔗 **Flask-CORS** | Frontend/backend CORS erişimi |

## 🏗️ Mimari

```text
┌─────────────────────────────────────────┐
│              index.html                 │
│  Video Preview / Logo / Text / Controls │
└───────────────────┬─────────────────────┘
                    │ HTTP JSON
                    ▼
┌─────────────────────────────────────────┐
│                app.py                   │
│             Flask Backend               │
├─────────────────────────────────────────┤
│ /get-path   /render   /status /control │
└───────────────────┬─────────────────────┘
                    │ subprocess
                    ▼
┌─────────────────────────────────────────┐
│                  FFmpeg                 │
│       filter_complex + libx264          │
└───────────────────┬─────────────────────┘
                    ▼
           *_EBS_PREMIUM_OUTPUT.mp4
```

## 📁 Proje Yapısı

```text
ebs-studio-premium/
├── app.py          # Flask backend + FFmpeg kontrolü
├── index.html      # Frontend ve video düzenleme arayüzü
├── README.md       # Proje dokümantasyonu
├── LICENSE         # Apache 2.0 lisans metni
└── .gitignore      # Git hariç tutma kuralları
```

## ⚙️ Gereksinimler

- Windows üzerinde FFmpeg kurulumu
- Python 3.x
- Flask
- Flask-CORS
- Modern bir web tarayıcısı

Python bağımlılıklarını kurun:

```bash
pip install flask flask-cors
```

FFmpeg'in çalıştığını doğrulayın:

```bash
ffmpeg -version
```

## 🚀 Kurulum

Repository'yi klonlayın:

```bash
git clone https://github.com/ebubekirbastama/ebs-studio-premium.git
cd ebs-studio-premium
```

Ardından `app.py` içindeki:

```python
FFMPEG_EXE = r"C:\ffmpeg.exe"
```

satırını bilgisayarınızdaki gerçek FFmpeg executable yoluna göre düzenleyin.

Örnek:

```python
FFMPEG_EXE = r"C:\ffmpeg\bin\ffmpeg.exe"
```

## ▶️ Çalıştırma

Backend'i başlatın:

```bash
python app.py
```

Uygulama Flask'ı **5000 portunda** başlatır ve `index.html` dosyasını tarayıcıda açmayı dener.

Arayüz doğrudan HTML dosyası olarak açıldığında frontend, backend'e şu adres üzerinden istek gönderir:

```text
http://127.0.0.1:5000
```

## 🎬 Kullanım Akışı

1. **VIDEO** düğmesiyle MP4 dosyanızı seçin.
2. İsterseniz **LOGO** düğmesiyle PNG/JPG/WEBP görsel seçin.
3. Metin alanına eklemek istediğiniz yazıyı girin.
4. Metin rengini ve boyutunu ayarlayın.
5. Logo veya metin katmanını önizleme alanında sürükleyerek konumlandırın.
6. Logo için köşe tutamaçlarını kullanarak boyutu değiştirin.
7. **START RENDER** düğmesine basın.
8. FFmpeg çıktısını terminal alanından ve ilerleme yüzdesini alt durum çubuğundan takip edin.
9. Çıktı video, kaynak videonun bulunduğu klasörde `_EBS_PREMIUM_OUTPUT.mp4` son ekiyle oluşturulur.

## 🔌 Backend API

### `POST /get-path`

Yerel dosya seçim dialogunu açar.

Örnek istek:

```json
{
  "mode": "video"
}
```

`mode` değeri `video` veya `logo` olarak kullanılır.

### `POST /render`

Video işleme işlemini başlatır.

Temel veri yapısı:

```json
{
  "video": "C:/video/input.mp4",
  "logo": "C:/video/logo.png",
  "text": "EBS",
  "text_color": "#ffffff",
  "text_size": 60,
  "logo_pos": [20, 20],
  "logo_size": [300, 200],
  "text_pos": [40, 100]
}
```

### `GET /status`

Render durumunu JSON olarak döndürür:

```json
{
  "log": "...",
  "progress": 75,
  "status": "rendering"
}
```

### `POST /control`

Render işlemini durdurmak için kullanılır:

```json
{
  "action": "stop"
}
```

## 🎞️ FFmpeg İşleme Mantığı

Backend, logo varsa videoya `overlay`, metin varsa `drawtext` filtresi uygular. Çıktı H.264 ile encode edilir:

```text
Input Video
     │
     ├──── Logo ────► scale ──► overlay
     │
     └──── Text ────► drawtext
                         │
                         ▼
                     libx264
                         │
                         ▼
              EBS_PREMIUM_OUTPUT.mp4
```

## ⚠️ Mevcut Kod Durumu ve Bilinen Noktalar

Bu README kaynak kodunun mevcut durumuna göre hazırlanmıştır. Repository'de olmayan dosyalar veya henüz uygulanmamış özellikler varmış gibi gösterilmemiştir.

Mevcut `app.py` içerisinde `threading.Thread` kullanan render fonksiyonunda `time` modülü kullanılmasına rağmen `import time` satırı bulunmamaktadır. FFmpeg ilerleme döngüsünün beklenen şekilde çalışması için bu kodun düzeltilmesi gerekir.

Ayrıca `get_video_duration()` FFmpeg çıktısını ayrıştırarak süre bulduğu için farklı FFmpeg sürümleri veya video metadata formatlarıyla ayrıca test edilmelidir.

## 🔐 Güvenlik

Bu uygulama yerel dosya yollarını Flask endpoint'lerine gönderir ve yerel FFmpeg executable'ını çalıştırır. Bu nedenle production/public network ortamında doğrudan yayınlanması önerilmez.

Önerilen önlemler:

- Flask development server'ını internete açmayın.
- `/render` endpoint'ini yetkisiz kullanıcılara sunmayın.
- Kullanıcıdan gelen dosya yollarını doğrulayın.
- Render işlemlerinde kaynak ve çıktı klasörlerini sınırlandırın.
- Dosya adı ve FFmpeg filtre parametrelerini güvenli biçimde escape edin.
- Production kullanımında authentication ve uygun bir WSGI sunucusu kullanın.

## 🛠️ Geliştirme Yol Haritası

- [ ] `time` import eksikliğini düzeltmek
- [ ] FFmpeg yolunu environment variable üzerinden almak
- [ ] `requirements.txt` veya `pyproject.toml` eklemek
- [ ] Upload/path validation eklemek
- [ ] Render queue sistemi eklemek
- [ ] FFmpeg hata durumlarını UI'da göstermek
- [ ] Gerçek cancel/terminate durumunu doğru şekilde izlemek
- [ ] Çıktı klasörünü kullanıcı tarafından seçilebilir yapmak
- [ ] Daha fazla video formatı desteklemek
- [ ] Font seçimi ve font dosyası yönetimi eklemek
- [ ] Production deployment için güvenli backend yapılandırması eklemek

## 📄 Lisans

Repository'deki `LICENSE` dosyasında belirtilen lisans koşulları geçerlidir.

## 👤 Geliştirici

**Ebubekir Bastama**

GitHub: https://github.com/ebubekirbastama

---

⭐ Projeyi faydalı bulduysanız repository'ye yıldız bırakabilirsiniz.
