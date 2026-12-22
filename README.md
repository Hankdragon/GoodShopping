<p align="center">
  <img src="images/logo-icon.svg" alt="小電鋪 GoodShopping" width="96">
</p>

<h1 align="center">小電鋪 GoodShopping</h1>

<p align="center">
  我在蝦皮和 7-11 賣貨便上架的商品，整理成一個好逛的網站。<br>
  點商品就會前往平台的官方頁面下單。
</p>

<p align="center">
  <a href="https://hankdragon.github.io/GoodShopping/"><b>🔗 打開網站</b></a>
  ·
  <a href="https://shopee.tw/s1dkckzbys">蝦皮賣場</a>
  ·
  <a href="https://myship.7-11.com.tw/general/detail/GM2612181439314">7-11 賣貨便</a>
</p>

<p align="center">
  <img src="docs/screenshot-desktop.png" alt="電腦版首頁" width="720">
</p>

<p align="center">
  <img src="docs/screenshot-mobile.png" alt="手機版首頁" width="260">
  &nbsp;&nbsp;
  <img src="docs/screenshot-item.png" alt="手機版商品頁" width="260">
</p>

## 這是什麼

小電鋪是個人經營的商品介紹網站，賣的主要是電腦硬體裝修檢定材料、書籍、3C 配件和電子零件。

網站本身**不賣東西、不收款**，只負責介紹商品。下單、付款、出貨和退換貨都在蝦皮購物或 7-ELEVEN 賣貨便完成。

## 功能

- **商品列表**：用分類和關鍵字篩選，售完的商品收在最下面
- **商品頁**：每個商品有自己的網址，有說明、價格、版本照片和購買按鈕
- **分享卡片**：把商品分享到 LINE、FB 時，會顯示該商品的照片、名稱和價格
- **深淺模式**：可以選「跟隨系統」、淺色或深色
- **手機優先**：手機上購買按鈕固定在畫面底部
- **找得到**：附 sitemap 和商品結構化資料，方便 Google 收錄

## 技術

- 純 HTML、CSS、JavaScript，沒有使用框架，網頁就是一個 `index.html`
- 商品資料都放在 `links.json`，改資料不用動程式
- `build.py` 會產生每個商品的獨立頁面和分享卡片
- 用 GitHub Pages 架設（`main` 分支根目錄）

## 檔案結構

```
GoodShopping/
├── index.html        網站本體（版面、樣式、程式）
├── links.json        商品、關於我們、聯絡方式、法律條款
├── build.py          產生商品頁、分享卡片、sitemap
├── item/<id>/        每個商品的頁面（build.py 產生，不要手動改）
├── images/
│   ├── logo-icon.svg       Logo 圖示（網站圖示由它產生）
│   ├── og-v2.png           網站分享卡片
│   ├── og/                 每個商品的分享卡片（build.py 產生）
│   └── shop/               商品照片
├── docs/             README 用的截圖
├── sitemap.xml       給 Google（build.py 產生）
└── robots.txt
```

## 新增或修改商品

1. 編輯 `links.json` 的 `items`
2. 執行 `python3 build.py`
3. 提交並推送到 `main`，大約 1～2 分鐘後網站就會更新

商品範例：

```json
{
  "id": "hw-repair-station1",
  "name": "（最新 Type-C 藍牙版）硬體裝修乙級 第一站電路範本",
  "store": "shopee",
  "category": "考證材料",
  "price": "NT$499 – NT$599",
  "note": "列表上顯示的一句簡短說明",
  "url": "https://tw.shp.ee/VbKWKKF5",
  "image": "images/hw-repair-station1-v2.jpg",
  "details": [
    "商品頁的說明，一行一段",
    "!開頭加驚嘆號的段落會用紅字強調"
  ]
}
```

### 欄位說明

| 欄位 | 必填 | 說明 |
| --- | --- | --- |
| `id` | ✔ | 英文代號，會變成網址 `item/<id>/`，建立後不要改 |
| `name` | ✔ | 商品名稱 |
| `store` | ✔ | 主要購買平台：`shopee`（蝦皮）、`seven`（7-11 賣貨便）、`web`（一般網頁） |
| `url` | ✔ | 購買連結 |
| `category` |  | 分類，會自動變成篩選按鈕 |
| `price` |  | 價格文字，例如 `NT$99` 或 `NT$99 – NT$150` |
| `note` |  | 一句話說明，顯示在列表和分享卡片 |
| `image` |  | 商品照片路徑 |
| `details` |  | 商品頁說明（陣列，一行一段，`!` 開頭為紅字） |
| `also` |  | 其他購買平台，例如 `[{ "store": "seven", "url": "…" }]` |
| `versions` |  | 版本照片，例如 `[{ "label": "新版", "caption": "Type-C 接口", "price": "NT$599", "image": "…" }]` |
| `soldout` |  | `true`：標示售完，收進「已售完商品」 |
| `status` |  | `"coming"`：標示即將推出 |
| `featured` |  | `true`：放在首頁最上面的大橫幅 |

> 換照片時請用**新的檔名**（例如 `-v2.jpg`），避免手機或 LINE 讀到舊的快取圖片。

### 其他內容

也都在 `links.json`：

- `about`：關於我們頁面，一行一段
- `contact`：聯絡方式（`email`、`line`、`instagram`、`facebook`、`shopee_shop`、`myship`），有填的才會顯示
- `legal`：隱私權政策與使用條款

## build.py

```bash
pip install playwright && playwright install chromium   # 第一次才需要
python3 build.py
```

會產生：

- `item/<id>/index.html`：每個商品的獨立頁面，標題、說明、分享卡片都是該商品的
- `images/og/<id>-<雜湊>.jpg`：商品分享卡片，名稱、價格或照片有變才會重做
- `sitemap.xml`、`robots.txt`

## 在自己電腦預覽

商品頁的網址包含 `/GoodShopping/`，所以要放在同名資料夾裡預覽：

```bash
mkdir -p /tmp/site && cp -r . /tmp/site/GoodShopping
cd /tmp/site && python3 -m http.server 8000
# 打開 http://localhost:8000/GoodShopping/
```

## 版權

© 小電鋪 Good Shopping，保留所有權利。網站的文字、設計與 Logo 未經同意請勿重製；部分商品照片的著作權屬原廠或供應商。
「蝦皮」「Shopee」「7-ELEVEN」「賣貨便」等商標屬各自權利人所有，本站與這些公司沒有合作或代理關係。
