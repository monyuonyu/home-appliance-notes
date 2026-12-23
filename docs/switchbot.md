# SwitchBot：クラウド API v1.1

[公式の文書](https://github.com/OpenWonderLabs/SwitchBotAPI)があるので、ここには実機で分かった差だけを書きます。

## 署名

`https://api.switch-bot.com/v1.1` に、次の見出しを付けて呼びます。

- `Authorization`：トークン
- `t`：今の時刻（ミリ秒）
- `nonce`：毎回変わる文字列
- `sign`：`トークン + t + nonce` を、シークレットで HMAC-SHA256 にして Base64 にしたもの

HTTP の番号ではなく、本文の `statusCode` を見ます。100 が成功です。

| `statusCode` | 見かけた場面 |
|---|---|
| 100 | 成功 |
| 160 | 知らない命令（unknown command） |
| 3005 | 値が合わない（invalid value） |

## 赤外線の機器（ハブ経由）

**状態は読めません。** 信号を送るだけなので、100 が返っても機器が動いたとは限りません。

| 種類 | 分かったこと |
|---|---|
| テレビ（`DIY TV`） | 決まった命令が通る。`volumeAdd` `volumeSub` `setMute` で確かめた |
| テレビのチャンネル番号 | **頭が大文字の `SetChannel` だけが通る**。`setChannel` は 160 |
| エアコン | `setAll` に `温度,モード,風量,電源`。公式の文書どおりで、モードは 1 自動・2 冷房・3 除湿・4 送風・5 暖房、風量は 1 自動・2 弱・3 中・4 強、電源は `on` か `off` |
| `Others`（サウンドバーなど） | 決まった命令は `turnOn` も含めて 3005。`commandType` を `customize` にして、アプリで付けたボタン名を送る |

`Others` のボタン名は API では取れません。記号もアプリの表記と同じでないと通りません。
手元では「音量＋」の＋が U+FF0B、「音量−」の − が U+2212 でした。

## サーキュレーター（Battery Circulator Fan、本体の版 V0.9）

公式の文書とは両方向にずれていました（2026年7月）。

| 命令 | 文書 | 実機 |
|---|---|---|
| `closeDelay`（切タイマー） | ある | **160 で断られる**。引数の形や名前を変えても同じ |
| `setOscillation`（左右の首振り） | ない | **通る**。`on` か `off` |
| `setVerticalOscillation`（上下の首振り） | ない | **通る**。`on` か `off` |
| `setWindMode` | ある | `direct` `natural` `sleep` `baby` |
| `setWindSpeed` | ある | 風のモードに関係なく送れる |
| `setNightLightMode` | ある | `off` `1` `2` |

止まっているときに風の設定を送ると、**成功と返るのに何も変わりません**。先に `turnOn` を送ります。

Webhook で届く値が、`status` で読んだ実際の値と合わないことがありました。
Webhook は「何か変わった」合図として使い、値は `status` で読み直すのが確実です。
