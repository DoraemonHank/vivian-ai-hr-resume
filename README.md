# Vivian 夏瑤｜AI × 人資 互動履歷

夏瑤 Vivian 的互動式履歷網站，純靜態 HTML，不需要建置工具或後端。

網址：https://doraemonhank.github.io/vivian-ai-hr-resume/

## 修改內容

- 履歷文字（經歷、數據、評價、AI 工具）：`src/data.js`
- 版面、動畫、作品集順序與圖說（`W` 陣列）：`src/warm.src.html`
- 大頭照：`src/photo.jpg`
- 作品集圖片：`img/`（`NN.jpg` 為大圖、`tNN.jpg` 為縮圖）

改完後執行 `python3 build.py` 重新產生 `index.html`，再提交並推送，GitHub Pages 會自動更新。
