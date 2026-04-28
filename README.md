# EBS Premium Creative Suite v15 🎬

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-lightgrey.svg)](https://flask.palletsprojects.com/)
[![FFmpeg](https://img.shields.io/badge/Engine-FFmpeg-green.svg)](https://ffmpeg.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

EBS Studio, video içeriklerine profesyonel logo (filigran) ve dinamik metin katmanları eklemek için geliştirilmiş, gücünü **FFmpeg** motorundan alan modern bir masaüstü video işleme arayüzüdür.

## ✨ Öne Çıkan Özellikler

* **İnteraktif Sürükle-Bırak:** Video üzerinde logo ve metinlerin konumunu fare ile canlı olarak belirleme.
* **Gelişmiş Metin Motoru:** Yazı tipi boyutu, renk ve gölge efektlerini anlık olarak özelleştirme.
* **Modern Kullanıcı Deneyimi:** Tailwind CSS ile güçlendirilmiş Glassmorphism arayüzü ve gerçek zamanlı render ilerleme çubuğu.
* **Yüksek Performanslı Render:** Flask backend üzerinden FFmpeg `libx264` kütüphanesi ile hızlı ve kayıpsız video çıkışı.
* **Otomatik Ölçeklendirme:** Arayüzdeki önizleme koordinatlarını videonun gerçek çözünürlüğüne göre otomatik olarak hesaplar.

## 🚀 Teknik Mimari

Proje iki ana katmandan oluşmaktadır:
1.  **Frontend:** Kullanıcı etkileşimi ve görsel konumlandırma için HTML5/JavaScript.
2.  **Backend:** Dosya yönetimi ve video işleme süreçlerini yöneten Python/Flask servisi.

## 🛠️ Kurulum ve Çalıştırma

### 1. Ön Koşullar
Sisteminizde **FFmpeg** kurulu olmalıdır. Kurulumdan sonra `ebs_final_engine.py` dosyası içerisindeki yolu güncelleyin:

```python
# ebs_final_engine.py
FFMPEG_EXE = r"C:\sizin\yolunuz\ffmpeg.exe"

## 🛠️ Kurulum
1. Bilgisayarınızda [FFmpeg](https://ffmpeg.org/) kurulu olmalıdır. `app.py` içindeki `FFMPEG_EXE` yolunu güncelleyin.
2. Gerekli Python kütüphanelerini kurun:
   ```bash
   pip install flask flask-cors
   ```
3. Uygulamayı başlatın:
   ```bash
   python app.py
   ```
 

👨‍💻 Geliştirici
Ebubekir Bastama - ebubekirbastama.com.tr


**Küçük Bir İpucu:** Kodun içindeki `FFMPEG_EXE = r"C:\ffmpeg.exe"` satırı kişiseldir. GitHub'a yüklemeden önce bu kısmın kullanıcı tarafından değiştirilmesi gerektiğini README'de belirtmen, projenin başkaları tarafından çalıştırılmasını kolaylaştıracaktır.

Yeni projen hayırlı olsun! Bir sonraki adımda bu projeyi bir `.exe` haline getirmek
