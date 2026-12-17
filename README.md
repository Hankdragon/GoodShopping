# Good_Shopping（小電舖）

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
