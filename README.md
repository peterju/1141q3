# 1141小考3

## 1141 Scripting 程式設計

:::info
**注意事項：**

- 本小考可參考任何書籍或網路資源，但嚴禁與他人討論或交流。
- 若發現抄襲，抄襲者與被抄襲者皆以 0 分計算。
- 若引用網路程式碼，請務必在該段旁加上註解標明出處。
- 請將完整專案上傳至 GitHub（公開或私有皆可），私有請加入老師 peterju.tw@gmail.com 為協作者。
- 並將儲存庫網址填入表單：[第3次小考繳交表單](https://forms.gle/Rajod4YJSAV6Awuu5)
- 繳交截止後請勿再 push，老師將以截止前最後一次 commit 為評分依據。
:::

:::danger
請於 12/14（日）24:00 前完成本次作業，逾期未交一律 0 分，無補繳機會。
:::

## 博客來 AI 書籍管理 API（FastAPI 實作）

我們已經在期中考用 Selenium 爬過博客來 LLM 書籍了，這次要把這些資料變成一個可以讓其他人（例如前端工程師或手機 App）呼叫的 RESTful API。

我們必須使用 FastAPI + SQLite + Pydantic 完成以下所有功能，並使用 Postman 進行測試。

### 資料庫建立
以下資料提供你手動使用 [DB Browser for SQLite](https://sqlitebrowser.org/) 工具，建立一個位於**專案根目錄**下的 **bokelai.db**（檔名請務必完全一致）。

#### 資料表結構（schema.sql）
```sql
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    publisher TEXT,
    price INTEGER NOT NULL,           -- 台幣
    publish_date TEXT,                -- 格式 YYYY-MM-DD
    isbn TEXT,
    cover_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 範例資料（sample_data.sql）
別管資料是否正確，僅用於測試之用
```sql
INSERT INTO books (title, author, publisher, price, publish_date, isbn, cover_url) VALUES
('ChatGPT 開發者聖經（第二版）', '陳建豪', '旗標', 680, '2025-02-01', '9789863128014', 'https://www.books.com.tw/img/001/100/12/0011001234.jpg'),
('Python × ChatGPT 網路爬蟲與資料分析', '林信良', '深智數位', 720, '2025-01-15', '9786263338909', 'https://www.books.com.tw/img/001/099/87/0010998765.jpg'),
('大規模語言模型 RAG 開發實戰', '王小川', '博碩', 750, '2025-03-10', '9786263339999', 'https://www.books.com.tw/img/001/100/45/0011004543.jpg'),
('LangChain 從入門到精通', '陳鍾誠', '深智數位', 690, '2025-02-20', '9786263337777', 'https://www.books.com.tw/img/001/100/23/0011002345.jpg'),
('AI 工程師傅：跟著 ChatGPT 學會提問、學會寫程式', '江湖人稱小賴', '旗標', 550, '2024-12-01', '9789863127654', 'https://www.books.com.tw/img/001/098/76/0010987654.jpg'),
('ChatGPT 與 AI 繪圖完全攻略', '文淵閣工作室', '碁峰', 580, '2025-01-20', '9789865023456', 'https://www.books.com.tw/img/001/099/12/0010991234.jpg'),
('RAG 進階實戰：知識庫增強生成式 AI', '嚴燦平', '博碩', 880, '2025-04-01', '9786267245123', 'https://www.books.com.tw/img/001/100/89/0011008923.jpg'),
('Prompt Engineering 提示工程聖經', '李俊毅', '旗標', 620, '2025-01-10', '9789863127987', 'https://www.books.com.tw/img/001/099/98/0010999876.jpg'),
('OpenAI API 完全實戰', '黃文隆', '深智數位', 650, '2024-12-25', '9786263336666', 'https://www.books.com.tw/img/001/099/54/0010995432.jpg'),
('比 RAG 更強：知識增強 LLM 應用實戰', '王文廣', '博碩', 780, '2025-03-15', '9786267245017', 'https://www.books.com.tw/img/001/100/67/0011006734.jpg'),
('生成式 AI 從零開始：ChatGPT + Stable Diffusion', '蔡明志', '碁峰', 599, '2025-02-05', '9789865027890', 'https://www.books.com.tw/img/001/100/01/0011000123.jpg'),
('LLM 大語言模型實戰', '林大貴', '深智數位', 799, '2025-03-01', '9786263338888', 'https://www.books.com.tw/img/001/100/34/0011003456.jpg'),
('ChatGPT 提問術：讓 AI 幫你賺錢', '陳小明', '旗標', 480, '2024-11-15', '9789863127345', 'https://www.books.com.tw/img/001/098/45/0010984543.jpg'),
('Agentic AI：讓 AI 自己做事', '張大衛', '博碩', 850, '2025-05-01', '9786267245345', 'https://www.books.com.tw/img/001/101/12/0011011234.jpg'),
('Python + OpenAI 實戰專案 50+', '許志仲', '深智數位', 680, '2025-01-30', '9786263339000', 'https://www.books.com.tw/img/001/100/56/0011005634.jpg'),
('Fine-tuning 大語言模型實戰', '李明哲', '博碩', 920, '2025-04-15', '9786267245678', 'https://www.books.com.tw/img/001/101/00/0011010034.jpg'),
('AI 產品經理的 100 個必備技能', '王小美', '旗標', 520, '2025-02-10', '9789863128123', 'https://www.books.com.tw/img/001/100/78/0011007834.jpg'),
('ChatGPT 商業應用 30 天速成', '劉德華', '碁峰', 499, '2024-12-10', '9789865026789', 'https://www.books.com.tw/img/001/099/34/0010993456.jpg'),
('從 LangChain 到 LangGraph：AI Agent 開發實戰', '陳大文', '深智數位', 740, '2025-03-20', '9786263339555', 'https://www.books.com.tw/img/001/100/89/0011008945.jpg'),
('生成式 AI 法律與倫理', '張律師', '博碩', 600, '2025-02-28', '9786267245000', 'https://www.books.com.tw/img/001/100/67/0011006756.jpg'),
('ChatGPT 教育革命', '李老師', '旗標', 530, '2025-01-05', '9789863127901', 'https://www.books.com.tw/img/001/099/89/0010998976.jpg'),
('向量資料庫與嵌入技術實戰', '吳工程師', '深智數位', 770, '2025-04-01', '9786263339999', 'https://www.books.com.tw/img/001/101/23/0011012345.jpg'),
('AI 繪圖 Midjourney + Stable Diffusion 完全攻略', '設計師小美', '碁峰', 620, '2025-02-15', '9789865028007', 'https://www.books.com.tw/img/001/100/45/0011004567.jpg'),
('企業導入 LLM 實戰指南', '資深顧問老王', '博碩', 950, '2025-05-10', '9786267245890', 'https://www.books.com.tw/img/001/101/45/0011014534.jpg'),
('ChatGPT 4o 與 GPTs 實戰', '技術總監阿明', '旗標', 660, '2025-03-05', '9789863128234', 'https://www.books.com.tw/img/001/100/99/0011009934.jpg'),
('RAG 最佳化：從理論到實作', '研究員小陳', '深智數位', 820, '2025-04-20', '9786263339876', 'https://www.books.com.tw/img/001/101/34/0011013456.jpg'),
('AI 安全與防禦性程式設計', '資安專家老張', '博碩', 790, '2025-03-30', '9786267245456', 'https://www.books.com.tw/img/001/101/12/0011011233.jpg'),
('ChatGPT 行銷文案 100 招', '行銷總監小花', '旗標', 499, '2024-12-20', '9789863127777', 'https://www.books.com.tw/img/001/099/67/0010996754.jpg'),
('Llama 3 與開源大模型實戰', '開源社群大神', '深智數位', 710, '2025-04-10', '9786263339888', 'https://www.books.com.tw/img/001/101/56/0011015634.jpg'),
('AI 客服機器人開發實戰', '客服經理阿華', '碁峰', 590, '2025-02-25', '9789865028121', 'https://www.books.com.tw/img/001/100/88/0011008834.jpg'),
('ChatGPT 與 Excel 自動化', '財務分析師小李', '旗標', 540, '2025-01-25', '9789863128015', 'https://www.books.com.tw/img/001/100/22/0011002234.jpg'),
('生成式 AI 商業模式', '創業家老劉', '博碩', 680, '2025-05-01', '9786267245999', 'https://www.books.com.tw/img/001/101/78/0011017834.jpg'),
('LangChain + Pinecone 實戰專案', '全端工程師阿傑', '深智數位', 760, '2025-03-25', '9786263339666', 'https://www.books.com.tw/img/001/101/01/0011010134.jpg'),
('ChatGPT 程式碼生成器', '碼農老王', '旗標', 570, '2025-02-01', '9789863128111', 'https://www.books.com.tw/img/001/100/55/0011005534.jpg'),
('AI 時代的創意寫作', '作家小陳', '碁峰', 520, '2025-01-18', '9789865027900', 'https://www.books.com.tw/img/001/100/11/0011001134.jpg'),
('RAG + Function Calling 實戰', '後端工程師大頭', '博碩', 830, '2025-04-25', '9786267245789', 'https://www.books.com.tw/img/001/101/44/0011014434.jpg'),
('ChatGPT 投資理財術', '理財達人小美', '旗標', 499, '2024-12-30', '9789863127888', 'https://www.books.com.tw/img/001/099/99/0010999934.jpg'),
('開源 LLM 微調實戰', 'AI 研究員小明', '深智數位', 890, '2025-05-15', '9786263339777', 'https://www.books.com.tw/img/001/101/66/0011016634.jpg'),
('AI 音樂生成實戰', '音樂製作人阿偉', '碁峰', 610, '2025-03-10', '9789865028234', 'https://www.books.com.tw/img/001/101/23/0011012344.jpg'),
('ChatGPT 與法律文件自動化', '律師小陳', '博碩', 720, '2025-04-05', '9786267245567', 'https://www.books.com.tw/img/001/101/33/0011013334.jpg'),
('生成式 AI 藝術創作', '藝術家小花', '旗標', 650, '2025-02-28', '9789863128222', 'https://www.books.com.tw/img/001/100/99/0011009945.jpg'),
('LangGraph 工作流實戰', '架構師老張', '深智數位', 780, '2025-05-01', '9786263339888', 'https://www.books.com.tw/img/001/101/77/0011017734.jpg'),
('AI 醫療應用實戰', '醫師小林', '博碩', 980, '2025-06-01', '9786267246005', 'https://www.books.com.tw/img/001/101/88/0011018834.jpg'),
('ChatGPT 遊戲腳本生成', '遊戲企劃阿傑', '旗標', 560, '2025-03-15', '9789863128333', 'https://www.books.com.tw/img/001/101/11/0011011134.jpg'),
('RAG 評估指標與優化', '研究員老王', '深智數位', 850, '2025-05-20', '9786263339998', 'https://www.books.com.tw/img/001/101/99/0011019934.jpg'),
('AI 翻譯實戰', '翻譯師小美', '碁峰', 590, '2025-03-01', '9789865028345', 'https://www.books.com.tw/img/001/101/22/0011012234.jpg'),
('ChatGPT 與 Notion 自動化', '效率達人小陳', '旗標', 510, '2025-02-10', '9789863128444', 'https://www.books.com.tw/img/001/101/00/0011010033.jpg'),
('LLMOps：大語言模型運維實戰', '運維工程師老李', '博碩', 920, '2025-06-10', '9786267246111', 'https://www.books.com.tw/img/001/102/11/0011021134.jpg'),
('AI 時代的教師必修課', '教育學者小王', '旗標', 550, '2025-03-20', '9789863128555', 'https://www.books.com.tw/img/001/101/55/0011015534.jpg'),
('生成式 AI 與元宇宙', '未來學家老趙', '深智數位', 799, '2025-05-30', '9786263339997', 'https://www.books.com.tw/img/001/102/00/0011020034.jpg');
```

### 專案結構要求（必須完全符合）
```
ai-books-api-exam3/
├── imgs/
│   ├── start.png
│   ├── swagger.png
│   ├── redoc.png
│   └── postman_test.jpg
├── main.py
├── database.py
├── models.py
├── bokelai.db
├── requirements.txt
├── .gitattributes
├── .gitignore
├── LICENSE
└── README.md
```

### 功能要求（總分 100 分）

1. **資料庫模組 database.py（20 分）**
   - 撰寫 `get_db_connection()` 函式回傳 conn（記得 `conn.row_factory = sqlite3.Row`）
   - 實作以下函式（必須含型別提示）：
     ```python=
     def get_db_connection() -> sqlite3.Connection
     def get_all_books(skip: int, limit: int) -> list[dict]
     def get_book_by_id(book_id: int) -> dict | None
     def create_book(title: str, author: str, publisher: str | None, price: int, publish_date: str | None, isbn: str | None, cover_url: str | None) -> int
     def update_book(book_id: int, title: str, author: str, publisher: str | None, price: int, publish_date: str | None, isbn: str | None, cover_url: str | None) -> bool
     def delete_book(book_id: int) -> bool
     ```
    - get_db_connection() 必須設定 row_factory = sqlite3.Row

2. **Pydantic 模型 models.py（10 分）**
   - `BookCreate`：用於 POST 與 PUT（所有欄位可選但 price 必須 > 0）
   - `BookResponse`：用於 API 回傳（一定要有 id 與 created_at）

3. **FastAPI 主程式 main.py（60 分）**
   必須實作以下 6 個端點（老師會用 Postman 逐一驗證）：

   | 方法   | 路徑                    | 功能                          | 回傳狀態碼       | 分數 |
   |--------|---------------------------|-------------------------------|------------------|------|
   | GET    | `/`                       | 回傳 {"message": "AI Books API"} | 200              | 10    |
   | GET    | `/books`                  | 分頁取得書籍（skip, limit）   | 200              | 10   |
   | GET    | `/books/{book_id}`        | 取得單一書籍                  | 200 或 404       | 10   |
   | POST   | `/books`                  | 新增一本書                    | 201              | 10   |
   | PUT    | `/books/{book_id}`        | 完整更新一本書                | 200 或 404       | 10   |
   | DELETE | `/books/{book_id}`        | 刪除一本書                    | 204 或 404       | 10   |

4. **程式品質與細節（10 分）**
   - 所有函式都要有型別提示與 docstring
   - 適當使用 HTTPException 處理 404
   - POST 成功要回傳 201
   - DELETE 成功要回傳 204（不用回傳內容）
   - README.md 必須包含以下截圖（直接把圖片 commit 到專案內，禁止外連）：
       - `uvicorn main:app --reload` 啟動畫面
       - Swagger UI（/docs）畫面
       - ReDoc (/redoc) 畫面
       - Postman 測試 GET /books、POST、DELETE 的成功截圖
   - 請建立一個 `imgs/` 資料夾存放所有截圖

### 繳交方式
1. 建立一個新的 GitHub 儲存庫（名稱自訂，例如 ai-books-api-exam3）
2. 把所有檔案（包含 bokelai.db 與截圖）完整 push
3. 將儲存庫網址貼到 Google 表單
4. 若儲存庫設 private，請加老師 peterju.tw@gmail.com 為協作者

### 參考執行畫面（老師會這樣測）
```bash
$ uvicorn main:app --reload
```

Postman 測試範例：
- GET    http://127.0.0.1:8000/books?skip=0&limit=5        → 回傳前 5 本
- POST   http://127.0.0.1:8000/books
  Body:
  ```json
  {"title":"測試書","author":"我","price":999}
  ```
- DELETE http://127.0.0.1:8000/books/51                  → 204


### README 包含圖片的參考
- https://github.com/othneildrew/Best-README-Template/blob/main/README.md
