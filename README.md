# Prompt Color Picker Scroll Fix

**配布版 · Release**　`v0.1.0`

> 表示が不自然なときは、ブラウザーの翻訳メニューで「原文を表示」または元の言語を選んでください。
>
> If the text looks wrong, choose “Show original” or select the original language in your browser’s translation menu.

Prompt All-in-One／Prompt All-in-One Neo使用時のWebUIのスクロールを軽くする無料の補助パッチです。色の情報を保存できず、タグの色を変えた直後にタグ一覧が消える不具合も修正します。また、Neo環境で確認された、色見本を押してもカラーピッカーが開かない問題と、詳細パレットの表示が崩れる問題も修正します。

A free companion patch that reduces WebUI scroll lag when using Prompt All-in-One or Prompt All-in-One Neo. It also prevents the tag list from disappearing after a color change when browser storage is full. It fixes two issues observed in Neo: the color picker fails to open when you click a color swatch, and the detailed palette displays incorrectly.

************************************************

## 実演動画 · Video demos

動画では、タグ一覧をスクロールする場面と、色選択パレットを閉じた状態での処理を比較します。ブラウザーの保存領域がいっぱいの状態でタグの色を変えた結果や、Neoでの色選択パレットの表示修正も紹介します。表示件数は、動画で選んだタブとタグ構成での一例です。

The demos compare tag-list scrolling and the work done for closed color pickers. They also show what happens when you change a tag’s color with browser storage full and show the Neo color picker layout fix. The counts shown are examples from the tab and tag set in the test.

| 日本語版 | English |
| --- | --- |
| [![日本語のデモ動画](https://i.ytimg.com/vi/vaDK7nhIEQ0/hqdefault.jpg)](https://youtu.be/vaDK7nhIEQ0) | [![English demo video](https://i.ytimg.com/vi/x1frKzqIOcA/hqdefault.jpg)](https://youtu.be/x1frKzqIOcA) |
| [YouTubeで実演を見る](https://youtu.be/vaDK7nhIEQ0) | [Watch the demo on YouTube](https://youtu.be/x1frKzqIOcA) |

************************************************

## 動作確認環境 · Tested environments

配布版 `v0.1.0` に収録した実行ファイルは、Windowsで次の4環境で動作を確認しています。

以下は2026年11月21日のWindows実機試験で使ったWebUIの構成です。
確認した操作と前提条件はツールごとに異なります。

The following WebUI configurations were used in the Windows tests on November 21, 2026.
Tested workflows and requirements vary by tool.

- **AUTOMATIC1111（A1111）**　`v1.10.1` ／ Gradio `3.41.2`  
  Git commit: `82a973c04367123ae98bd9abdf80d9eda9b910e2`
- **Stable Diffusion WebUI Forge**　`f2.0.1v1.10.1-previous-669-gdfdcbab6` ／ Gradio `4.40.0`  
  Git commit: `dfdcbab685e57677014f05a3309b48cc87383167`
- **Forge Neo**　`neo 2.28` ／ Python `3.13.15` ／ Gradio `4.40.0`  
  Git commit: `be88133c7d55234951d06e4636d72efe8d1c25c3`
- **EasyForgeNeo**　`neo 2.28` ／ Python `3.13.12` ／ Gradio `4.40.0`  
  Git commit: `fd64ddb9effa6b88fcb5123bcfba31926c61e3ff`

WebUI本体のコミット番号は、2026年12月10日に、11月21日の実機試験記録と各環境のGit履歴を照合して確認しました。
記載した確認環境以外での動作は保証していません。WebUIや依存拡張を更新した後も同様です。

The WebUI commits used in the November 21 tests were verified on December 10, 2026, against the test record and the local Git histories.
Operation outside the recorded test configurations is not guaranteed, including after WebUI or dependency updates.

パッチ導入前に、環境に合うプロンプト編集拡張を導入してください。

Install the matching prompt editor before applying the patch.

- **A1111 / Stable Diffusion WebUI Forge**  
  [Prompt All-in-One](https://github.com/Physton/sd-webui-prompt-all-in-one)

- **Forge Neo / EasyForgeNeo**  
  [Prompt All-in-One Neo](https://github.com/eduardoabreu81/sd-webui-prompt-all-in-one-neo)

このパッチは認識できる対象ファイルに適用されます。

The patch applies to the upstream files it recognizes.

************************************************

### Forge Neo 2.34での追加確認 · Additional Forge Neo 2.34 testing

Windowsの公式Forge Neo 2.34とEasyForgeNeo（Forge Neo 2.34）で、配布版 `v0.1.0` の動作を確認しました。いずれも Prompt All-in-One Neo（コミット `2412df2960be2ddf01b1e97bceaeafcc9edb56b2`）を併用しています。

The existing `v0.1.0` release was tested on Windows with official Forge Neo 2.34 and EasyForgeNeo running Forge Neo 2.34. Both setups used Prompt All-in-One Neo at commit `2412df2960be2ddf01b1e97bceaeafcc9edb56b2`.

#### Prompt All-in-One Neo `acb891a6` の互換性メモ · Compatibility note for Prompt All-in-One Neo `acb891a6`

WindowsのEasyForgeNeo（Forge Neo 2.34）で、Prompt All-in-One Neo `acb891a6` では色見本をクリックしてもパレットが開きませんでした。上記の動作確認済みの組み合わせは `2412df2960be2ddf01b1e97bceaeafcc9edb56b2` です。

On Windows with EasyForgeNeo running Forge Neo 2.34, clicking the color swatch with Prompt All-in-One Neo `acb891a6` did not open the palette. The verified combination above uses `2412df2960be2ddf01b1e97bceaeafcc9edb56b2`.

## 症状と修正内容 · Symptoms and fixes

- **ページのスクロール**　閉じた色選択パレットの位置計算を省き、ホイール操作の負荷を抑えます。開いたパレットはスクロールに追従します。  
  **Page scrolling.** The patch reduces scroll lag by skipping position updates for closed pickers. Open pickers follow the page as it scrolls.

- **タグの色変更**　ブラウザーの保存領域が満杯でも、色変更後にタグ一覧の表示を保ちます。保存できなかった色履歴は、そのページを開いている間だけ使えます。  
  **Tag colors.** The tag list stays visible after a color change when browser storage is full. Unsaved color history lasts until the page reloads.

- **Prompt All-in-One Neoで確認した色選択パレットの不具合**　色見本を押してもパレットが開かない問題と、彩度エリアや色入力欄の表示崩れを修正します。  
  **Color picker issues observed in Prompt All-in-One Neo.** The patch fixes the picker failing to open when you click a color swatch and corrects the layout of the saturation area and color inputs.

************************************************

## Windows実機で確認した操作 · Tested workflows

- **A1111**  
  色変更、リセット、復元、パレットを開いた状態でのホイール操作。  
  Color changes, reset, restoration, and mouse-wheel scrolling with the picker open.

- **Stable Diffusion WebUI Forge**  
  HEXで色を変更・復元、パレット開閉、ホイール操作。  
  HEX color changes and restoration, opening and closing the picker, and mouse-wheel scrolling.

- **Forge Neo**  
  色の操作、パレットを開いた状態でのページの上下スクロール。  
  Color editing and page scrolling in both directions with the picker open.

- **EasyForgeNeo**  
  パレットを開いた状態でのページの上下スクロール、設定色の保持。  
  Page scrolling in both directions with the picker open and retention of the saved color.

************************************************

## 入手・導入 · Download and install

1. このリポジトリの **Releases** から `sd-webui-prompt-color-picker-scroll-fix-v0.1.0.zip` を入手し、展開します。  
   Download `sd-webui-prompt-color-picker-scroll-fix-v0.1.0.zip` from this repository’s **Releases** and extract it.
2. WebUIを完全に終了し、旧版の同じパッチを `extensions` の外へ退避します。  
   Fully stop the WebUI and move any older copy of this patch outside `extensions`.
3. 展開した `sd-webui-prompt-color-picker-scroll-fix` フォルダーを `extensions` の直下に1つだけ置きます。`scripts` が直接入っているフォルダーを使います。  
   Place one copy of the `sd-webui-prompt-color-picker-scroll-fix` folder directly under `extensions`. Use the folder containing `scripts` directly.
4. WebUIを起動してブラウザーで `Ctrl+F5` を押します。試験用タグの色を変えても一覧が残ることを確認し、色を元に戻します。パレットの開閉それぞれで、画面をホイールで上下にスクロールできることも確認します。  
   Start the WebUI and press `Ctrl+F5` in the browser. Change a test tag’s color, check that the tag list stays visible, and restore the original color. Use the mouse wheel to scroll the page with the picker both open and closed.

### Forge Neoの拡張一覧から導入 · Install from the Forge Neo extension index

Prompt All-in-One Neoを先に導入してください。このパッチをZIPで入れている場合は、Forge Neoを終了し、既存の `sd-webui-prompt-color-picker-scroll-fix` フォルダーを `extensions` の外へ移してから起動します。Forge Neoで **Extensions → Available** を開き、**Load from Index** を押します。**🟢 Prompt Color Picker Scroll Fix** の行で **Install** を押し、Forge Neoを再起動してブラウザーで `Ctrl+F5` を押します。

Install Prompt All-in-One Neo first. If you installed this patch from the ZIP, shut down Forge Neo, move the existing `sd-webui-prompt-color-picker-scroll-fix` folder outside `extensions`, and start Forge Neo again. Open **Extensions → Available** and click **Load from Index**. Click **Install** next to **🟢 Prompt Color Picker Scroll Fix**, restart Forge Neo, and press `Ctrl+F5` in your browser.

[Forge Neo拡張一覧 · Forge Neo Extensions Index](https://github.com/eduardoabreu81/forge-neo-extensions)

************************************************

## 更新・取り外し · Update and remove

ZIP版の更新も同じ手順で行います。
取り外すときはWebUIを終了し、パッチのフォルダーを `extensions` の外へ移します。
前の版へ戻す場合は退避したパッチを1つ戻します。
WebUIを再起動してブラウザーを再読み込みします。

For a ZIP update, follow the same steps with the new ZIP. To uninstall, stop the WebUI and move the
patch folder outside `extensions`. To roll back, restore one backed-up copy. Restart and reload the
browser.

************************************************

## ライセンスとクレジット · License and credits

AGPL-3.0-only. Prompt All-in-One原版はPhyston、Neo版はEduardo Abreuと各プロジェクトの貢献者によるものです。  
AGPL-3.0-only. Thanks to Physton for Prompt All-in-One, Eduardo Abreu for Prompt All-in-One Neo,
and their contributors.

[LICENSE](LICENSE) · [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES.md)

************************************************

## サポート案内 · Support

サポートは、このREADMEとリリースノートでの案内です。
動作確認の範囲と導入手順は上の各項目をご覧ください。
導入後に表示が崩れた場合は、「更新・取り外し」の手順で拡張を外すか、退避した前の版に戻してください。

Support is provided through this README and the release notes. See the sections above for tested
configurations and installation steps. If you encounter display issues after installation, follow
“Update and remove” to remove the extension or restore a backed-up version.

************************************************

## 関連作品 · Related projects

**Extra Networks Drawer**は、LoRAやチェックポイントの一覧を画面右側の開閉式パネルに配置するWebUI拡張です。
[Drawer本体をBOOTHで見る（480円）](https://forge-app.booth.pm/items/9343795?utm_source=github&utm_medium=referral&utm_campaign=extra_networks_drawer)

**Extra Networks Drawer** puts the LoRA and checkpoint browser in a collapsible right-hand panel.
[See Extra Networks Drawer on BOOTH (¥480)](https://booth.pm/en/items/9343795?utm_source=github&utm_medium=referral&utm_campaign=extra_networks_drawer)

************************************************

## 開発を支援する · Support development

**Prompt Color Picker Scroll Fix** は無料で配布しています。
役に立ったら、[Ko-fi](https://ko-fi.com/noyoshimatsu)でこのツールの開発を応援していただけるとうれしいです。
支援は任意です。

**Prompt Color Picker Scroll Fix** is available as a free download. If you find it
useful, you’re welcome to support its development on [Ko-fi](https://ko-fi.com/noyoshimatsu). Contributions are optional.
