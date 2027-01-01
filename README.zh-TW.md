# EdgeWeave for Metalio E-Ink 4（非官方）

最新的這一版預覽還沒有在實機上驗證，只通過自動測試與模擬。

[English](README.md)

給 Metalio E-Ink 4（ESP32-S3、3.97 吋電子紙）用的韌體映像，把原廠系統換成 [EdgeWeave](https://github.com/edgeweave-labs/edgeweave)。
已經在跑 EdgeWeave 的裝置會到這裡找更新，驗過簽章後自己安裝。

從 GitHub 抓更新時，裝置只接受有發布簽章的映像。使用者自己的 Hub 如果已配對，也能推送自己編的韌體。裝置在這條路上查的是配對，主程式和救援模式都一樣。

**這是預覽版。** 目前只在我們自己的一台實機上跑過，還有不順的地方。安裝前請先看[適用範圍與限制](#適用範圍與限制)。

**這不是官方韌體。** 它不是 Metalio E-Ink 4 的原廠製作、檢查或支援的；用到裝置名稱，只是為了說明適用的機型。

這個 repo 放的是做好的映像和說明文件。這個裝置的系統原始碼還沒有公開；它用到的程式庫已經公開：
[EdgeWeave SDK](https://github.com/edgeweave-labs/edgeweave-sdk)、[BorrowLink](https://github.com/edgeweave-labs/borrowlink)、[Molt](https://github.com/edgeweave-labs/molt)。

## 適用範圍與限制

| | |
|---|---|
| 裝置 | 只有 Metalio E-Ink 4，不能裝在別的板子上 |
| 從哪裡裝 | **只給已經在跑 EdgeWeave 的裝置。** 目前沒有辦法從原廠系統直接安裝，這裡也沒有先備份原廠系統的工具 |
| 測試過的 | 一台實機，加上模擬器 |
| 語言 | 畫面只有繁體中文 |
| 時區 | 固定 UTC+8 |
| 單獨就能用 | 鎖定畫面、首頁、時鐘、設定、Wi-Fi、從這個 repo 更新 |
| 要有 EdgeWeave Hub | App 商店、資料來自 Hub 的 App、藍牙借網路、救援模式。**目前還不能和你自己的 Hub 配對** |
| 天氣 | 沒有預設來源。沒設來源時，首頁只顯示日期 |
| 沒有保護到的 | 沒有開 flash 加密和 secure boot：拿到裝置的人可以讀出或換掉裡面的內容 |

不提供任何保證，見 [LICENSE](LICENSE)。更新失敗會自己退回（見下方），但安裝的風險由你自己承擔。

v0.3.25 中，Wi-Fi 已取得 IP、兩個外網探測都失敗時，若 App 對某個網址的 Wi-Fi 傳輸失敗，15 秒內在同一條 Wi-Fi 連線上再次請求該網址，才會改用可用的 4G 或借網路。其他目的地仍走 Wi-Fi。Wi-Fi 沒有取得 IP 時，沿用原本的借網規則。

## 安裝更新

在裝置上打開「設定」›「更新」。裝置會找新版本、顯示版號、下載，然後重新開機。電量要高於 30%，或插著電源線。

下面每一項都符合，裝置才會安裝；有一項不符就留在原本的版本：

- 簽章是用目前這版韌體裡兩把公鑰之一對應的私鑰簽的。
- 這一版是給這塊板子的。
- 比現在的版本新，也比這台裝置確認過的每一版都新。
- 下載到的映像，大小和 SHA-256 與簽過的檔案一致。

## 自己核對下載的檔案

一個版本有這些檔案：

| 檔案 | 是什麼 |
|---|---|
| `metalio-e-ink4-v<版號>.bin` | 映像 |
| `metalio-e-ink4.release` | 簽過的文字檔：板子、版號、映像的大小、SHA-256、網址，以及用哪些提交建置的 |
| `metalio-e-ink4.first` | 簽過的文字檔：第一次安裝要寫的四個檔案，各自的位置、大小、SHA-256 |
| `metalio-e-ink4-v<版號>-bootloader.bin`、`-partitions.bin`、`-otadata.bin` | 第一次安裝用的開機程式、分割表和空白的開機紀錄；更新用不到 |
| `SHA256SUMS` | 其他每個檔案的 SHA-256 |
| `LICENSE`、`NOTICE`、`THIRD-PARTY-NOTICES.txt` | 使用條款；轉給別人時要和映像一起附上 |

需要 Python 3.9 以上和 `openssl`：

```sh
git clone https://github.com/edgeweave-labs/edgeweave-metalio-firmware.git
cd edgeweave-metalio-firmware
python3 verify.py metalio-e-ink4.release metalio-e-ink4-v<版號>.bin
```

[`verify.py`](verify.py) 先用 [`keys.txt`](keys.txt) 的公鑰核對簽章，再核對映像的大小和 SHA-256。全部符合就印出 `OK`、結束代碼 0；不符合會說哪裡不對、結束代碼 1。

只想手動比對雜湊的話：`sha256sum metalio-e-ink4-v<版號>.bin` 印出來的值，要和簽過的檔案裡 `sha256` 那一行相同。這只能看出下載有沒有壞掉，看不出檔案是誰做的；要靠簽章才看得出來。

簽章是 ECDSA P-256，簽的是 `signature` 那一行之前所有內容的 SHA-256；那一行放的是 r 和 s，各 32 位元組，寫成十六進位。

## 怎麼退回

更新之後，前一版會留在裝置上，直到下一次更新。

- **剛更新完**，新版還在試用。畫面上有兩個按鈕：「繼續用」留下新版，「退回舊版」換回舊的。
- **新版開不起來，或還沒確認就重新開機**，會自己回到舊版。
- **確認之後**，裝置不會再安裝更舊的版本，這樣別人就不能拿有漏洞的舊版來裝。如果某一版有問題，我們會發一個版號更高的新版。
- **完全開不了機時**，需要一條線和一台裝了 EdgeWeave 平台的電腦，或者用救援模式加上它的 Hub。救援模式（開機五秒內按下音量減，並按住五秒）不能從這個 repo 更新，所以不在 Hub 旁邊時，裝置會先提醒，要再按住一次才會進去；沒有綁定 Hub 的裝置不會進去。

要回到原廠系統，需要原廠系統的備份和一條線，這裡都沒有提供。

## 隱私

映像裡沒有任何人的 Wi-Fi 名稱、密碼、金鑰或 Hub 位址。裝置找更新時會連到 github.com，對方看得到你的網路位址，和一般下載一樣。連上 Wi-Fi 後，裝置還會不定時確認外網通不通：每次向兩個公開網址 `www.google.com`（Google）和 `cp.cloudflare.com`（Cloudflare）各送一個不帶任何 App 資料的連線測試（HTTPS HEAD 請求）。這兩個網站同樣看得到你的網路位址。裝置不會另外傳資料給我們。

## 授權

EdgeWeave for Metalio E-Ink 4（非官方） 採用 [PolyForm Noncommercial License 1.0.0](LICENSE)：非商業用途可以使用、修改、轉給別人。**禁止商用**；商業用途請另外向 EdgeWeave Labs 洽談授權。

其他作者的部分維持各自的授權，列在 [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)。轉給別人時，請把 [NOTICE](NOTICE) 和那個檔案一起附上。

## 協助與安全性

- 用起來有問題：開一個 issue，寫上版號（「設定」›「關於」）和你做了什麼。
- 安全性問題：請不要開 issue，見 [SECURITY.md](SECURITY.md)（英文）。
- 想送修改過來：見 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）。
