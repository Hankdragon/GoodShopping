# Good_Shopping

蝦皮與 7-Eleven 的好物購物連結頁。

## 新增或修改商品

只要編輯 `links.json` 裡的 `items`，網頁會自動讀取並顯示，不用改 HTML。

```json
{
  "name": "商品名稱",
  "store": "shopee",
  "category": "分類（會變成篩選按鈕）",
  "price": "NT$ 199",
  "note": "一句推薦說明（可留空）",
  "url": "https://商品連結",
  "image": "https://商品圖片網址（可留空）"
}
```

- `store`：蝦皮填 `shopee`，7-Eleven 填 `seven`
- 分類會依照填的內容自動產生篩選按鈕
