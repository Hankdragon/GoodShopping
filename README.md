# GoodShopping（小電鋪）

蝦皮與 7-Eleven 的好物購物連結頁。

## 新增或修改商品

只要編輯 `links.json` 裡的 `items`，網頁會自動讀取並顯示，不用改 HTML。

```json
{
  "id": "英文代號（會變成詳細頁網址，例如 hw-repair-station1）",
  "name": "商品名稱",
  "store": "shopee",
  "category": "分類（會變成篩選按鈕）",
  "price": "NT$ 199",
  "note": "一句推薦說明（可留空）",
  "url": "https://商品連結",
  "image": "images/圖片檔名.jpg 或圖片網址（可留空）",
  "details": [
    "詳細頁的商品說明，一行一段",
    "!開頭加驚嘆號的段落會用醒目顏色顯示"
  ]
}
```

- `store`：蝦皮填 `shopee`，7-Eleven 填 `seven`
- 分類會依照填的內容自動產生篩選按鈕
- 點商品卡片會進入詳細頁，網址是 `#/item/<id>`，可以單獨分享
- 換圖片時請用新的檔名，避免手機讀到舊的快取圖片
- 某個商店沒有商品時，該分頁會自動隱藏；加入商品後會自動出現

## 關於我們、聯絡方式

也在 `links.json` 裡修改：

- `about`：關於我們頁面的文字，一行一段
- `contact`：聯絡方式，有填的才會顯示
  - `line`：LINE ID 或加好友連結
  - `email`：Email 地址
  - `instagram`：IG 帳號或網址
  - `facebook`：粉專名稱或網址
  - `shopee_shop`：蝦皮賣場網址
  - `myship`：7-11 賣貨便賣場網址

## 同一個商品在兩個平台都有賣

在商品裡加 `also`，詳細頁就會出現兩個購買按鈕，兩個分頁也都會出現這個商品：

```json
"also": [
  { "store": "seven", "url": "https://myship.7-11.com.tw/..." }
]
```

## 版本照片（versions）

商品有不同版本時，加上 `versions`，詳細頁會出現「舊版與新版」並排照片：

```json
"versions": [
  { "label": "舊版", "caption": "USB-B 接口", "image": "images/station1-old.jpg" },
  { "label": "新版", "caption": "Type-C 接口", "image": "images/station1-new.jpg" }
]
```

## 改完 links.json 之後：執行 build.py

```
python3 build.py
```

會自動產生：

- `item/<id>/`：每個商品自己的網址（例如 `item/hw-repair-station1/`），分享到 LINE、FB 會顯示該商品的卡片
- `images/og/`：每個商品的分享卡片（1200×630，價格或照片改了會自動重做）
- `sitemap.xml`、`robots.txt`：給 Google 用

需要 Python 和 Playwright（`pip install playwright && playwright install chromium`）。
售完的商品會自動收進首頁下方的「已售完商品」。
