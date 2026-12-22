# -*- coding: utf-8 -*-
"""
LoRA Librarian - Language / Dil / 言語 / 语言 Module
Merkezi çok dilli (TR/EN/JA/ZH) metin sözlüğü.
Central multilingual (TR/EN/JA/ZH) text dictionary.
中央集約された多言語（TR/EN/JA/ZH）テキスト辞書。
中央多语言（TR/EN/JA/ZH）文本字典。
"""

TRANSLATIONS = {
    "app_title": {
        "tr": "LoRA Librarian - AI Model Kütüphane Yöneticisi",
        "en": "LoRA Librarian - AI Model Library Manager",
        "ja": "LoRA Librarian - AIモデルライブラリ管理ツール",
        "zh": "LoRA Librarian - AI模型库管理工具",
    },

    # Top bar
    "api_key_label": {
        "tr": "🔑 Civitai API Anahtarı (Opsiyonel):",
        "en": "🔑 Civitai API Key (Optional):",
        "ja": "🔑 Civitai APIキー（任意）：",
        "zh": "🔑 Civitai API 密钥（可选）：",
    },
    "lang_tr": {"tr": "Türkçe", "en": "Turkish", "ja": "トルコ語", "zh": "土耳其语"},
    "lang_en": {"tr": "İngilizce", "en": "English", "ja": "英語", "zh": "英语"},
    "lang_ja": {"tr": "Japonca", "en": "Japanese", "ja": "日本語", "zh": "日语"},
    "lang_zh": {"tr": "Çince", "en": "Chinese", "ja": "中国語", "zh": "中文"},
    "theme_dark": {"tr": "Koyu", "en": "Dark", "ja": "ダーク", "zh": "深色"},
    "theme_light": {"tr": "Açık", "en": "Light", "ja": "ライト", "zh": "浅色"},

    # Tabs
    "tab_checkpoint": {"tr": "🏰 Checkpoint Düzenle", "en": "🏰 Edit Checkpoints", "ja": "🏰 チェックポイント整理", "zh": "🏰 整理 Checkpoint"},
    "tab_lora": {"tr": "🎨 LoRA Düzenle", "en": "🎨 Edit LoRAs", "ja": "🎨 LoRA整理", "zh": "🎨 整理 LoRA"},
    "tab_clean": {"tr": "🧹 Akıllı Temizlik", "en": "🧹 Smart Cleanup", "ja": "🧹 スマートクリーンアップ", "zh": "🧹 智能清理"},
    "tab_rename": {"tr": "🏷️ İsim & Trigger", "en": "🏷️ Rename & Triggers", "ja": "🏷️ 名前とトリガー", "zh": "🏷️ 重命名与触发词"},
    "tab_duplicate": {"tr": "🧬 Kopya Bulucu", "en": "🧬 Duplicate Finder", "ja": "🧬 重複ファイル検出", "zh": "🧬 重复文件查找"},

    # Path pickers
    "folder_checkpoint": {"tr": "Düzenlenecek Checkpoint Klasörü:", "en": "Checkpoint Folder to Organize:", "ja": "整理するチェックポイントフォルダ：", "zh": "要整理的 Checkpoint 文件夹："},
    "folder_lora": {"tr": "Düzenlenecek LoRA Klasörü:", "en": "LoRA Folder to Organize:", "ja": "整理するLoRAフォルダ：", "zh": "要整理的 LoRA 文件夹："},
    "folder_scan": {"tr": "Taranacak Ana Klasör:", "en": "Main Folder to Scan:", "ja": "スキャンするメインフォルダ：", "zh": "要扫描的主文件夹："},
    "folder_trash": {"tr": "Ayıklananların Gideceği Klasör (Çöp/Arşiv):", "en": "Destination for Removed Items (Trash/Archive):", "ja": "除外されたファイルの移動先（ゴミ箱/アーカイブ）：", "zh": "移除项目的目标文件夹（回收站/存档）："},
    "browse": {"tr": "Gözat", "en": "Browse", "ja": "参照", "zh": "浏览"},
    "history_window_title": {"tr": "Klasör Geçmişi", "en": "Folder History", "ja": "フォルダ履歴", "zh": "文件夹历史记录"},
    "history_empty": {"tr": "Henüz geçmiş yok.", "en": "No history yet.", "ja": "まだ履歴はありません。", "zh": "暂无历史记录。"},

    # Organize settings
    "switch_base_model": {"tr": "Tabana Göre (SDXL, Flux, Krea, Anima vb.)", "en": "By Base Model (SDXL, Flux, Krea, Anima etc.)", "ja": "ベースモデル別（SDXL、Flux、Krea、Animaなど）", "zh": "按基础模型分类（SDXL、Flux、Krea、Anima 等）"},
    "switch_fetch_meta": {"tr": "Eksik Kapakları/JSON'ları İndir", "en": "Download Missing Covers/JSON", "ja": "不足しているカバー画像/JSONをダウンロード", "zh": "下载缺失的封面/JSON"},
    "switch_category": {"tr": "Kategoriye Göre (Konsept, Arkaplan & Poz)", "en": "By Category (Concept, Background & Poses)", "ja": "カテゴリー別（コンセプト・背景・ポーズ）", "zh": "按类别分类（概念、背景与姿势）"},
    "creator_folder_label": {"tr": "Yaratıcıya (Creator) Göre Klasörle:", "en": "Organize by Creator:", "ja": "作成者別にフォルダ分け：", "zh": "按创作者整理："},
    "creator_hint": {"tr": "↳ 'Sadece Listeyi' seçerseniz aranacak isimleri buraya alt alta yazın:", "en": "↳ If you choose 'List Only', type the usernames below, one per line:", "ja": "↳「リストのみ」を選択した場合、検索するユーザー名を1行ずつ入力してください：", "zh": "↳ 如果选择“仅列表”，请在下方逐行输入要匹配的用户名："},
    "creator_mode_off": {"tr": "Kapalı", "en": "Off", "ja": "オフ", "zh": "关闭"},
    "creator_mode_all": {"tr": "Tüm Kullanıcıları Ayır", "en": "Separate All Creators", "ja": "すべての作成者を分ける", "zh": "分离所有创作者"},
    "creator_mode_list": {"tr": "Sadece Listedekileri Ayır", "en": "Only Separate Listed Ones", "ja": "リストにある作成者のみ分ける", "zh": "仅分离列表中的创作者"},
    "conflict_label": {"tr": "Aynı İsimde Dosya Çakışırsa:", "en": "If a Filename Conflict Occurs:", "ja": "同名ファイルが競合した場合：", "zh": "如果文件名发生冲突："},
    "conflict_rename": {"tr": "Yeniden Adlandır", "en": "Rename", "ja": "名前を変更", "zh": "重命名"},
    "conflict_skip": {"tr": "Es Geç (Dokunma)", "en": "Skip (Leave As Is)", "ja": "スキップ（そのままにする）", "zh": "跳过（保持不变）"},
    "conflict_overwrite": {"tr": "Üzerine Yaz (Eskisini Sil)", "en": "Overwrite (Delete Old)", "ja": "上書き（古いファイルを削除）", "zh": "覆盖（删除旧文件）"},

    "btn_organize_checkpoint": {"tr": "▶ Checkpointleri Düzenle", "en": "▶ Organize Checkpoints", "ja": "▶ チェックポイントを整理", "zh": "▶ 整理 Checkpoint"},
    "btn_organize_lora": {"tr": "▶ LoRA'ları Düzenle", "en": "▶ Organize LoRAs", "ja": "▶ LoRAを整理", "zh": "▶ 整理 LoRA"},
    "btn_start_clean": {"tr": "▶ Temizliği Başlat", "en": "▶ Start Cleanup", "ja": "▶ クリーンアップを開始", "zh": "▶ 开始清理"},

    # Cleanup tab
    "switch_old_versions": {"tr": "Eski Sürümleri Çöpe Taşı (Yenisi varsa eskisini ayıklar)", "en": "Move Old Versions to Trash (removes old ones if a newer version exists)", "ja": "古いバージョンをゴミ箱へ移動（新しいバージョンがある場合、古い方を除外）", "zh": "将旧版本移至回收站（如存在更新版本则移除旧版本）"},
    "switch_low_rating": {"tr": "Düşük Puanlıları Çöpe Taşı", "en": "Move Low-Rated Models to Trash", "ja": "低評価のモデルをゴミ箱へ移動", "zh": "将低评分模型移至回收站"},
    "min_rating_label": {"tr": "Min Puan:", "en": "Min Rating:", "ja": "最低評価：", "zh": "最低评分："},
    "conflict_trash_label": {"tr": "Çöp Klasöründe Çakışma Olursa:", "en": "If a Conflict Occurs in the Trash Folder:", "ja": "ゴミ箱フォルダで競合が発生した場合：", "zh": "如果回收站文件夹中发生冲突："},

    # Rename & Trigger tab
    "rename_info_text": {
        "tr": "Civitai'den model adını çekip LoRA dosyasını ve aynı isimdeki tüm ilişkili dosyaları (.civitai.info, önizleme görselleri, .json vb.) yeni isme çevirir. Eksik trigger word'leri de Civitai verisinden ya da örnek görsellerin komutlarından (sadece ilgili kelimeleri, tüm komutu değil) çıkarıp kaydeder.",
        "en": "Fetches the model's title from Civitai and renames the LoRA file plus every related file sharing its name (.civitai.info, preview images, .json, etc.). Also fills in missing trigger words from Civitai's data or from sample-image prompts (only the relevant keywords, not the full prompt).",
        "ja": "Civitaiからモデル名を取得し、LoRAファイルと同名のすべての関連ファイル（.civitai.info、プレビュー画像、.jsonなど）の名前を変更します。トリガーワードが不足している場合は、Civitaiのデータまたはサンプル画像のプロンプト（プロンプト全体ではなく関連するキーワードのみ）から抽出して保存します。",
        "zh": "从 Civitai 获取模型名称，并重命名 LoRA 文件及所有同名的相关文件（.civitai.info、预览图片、.json 等）。同时会从 Civitai 数据或示例图片的提示词中（仅提取相关关键词，而非完整提示词）补全缺失的触发词。",
    },
    "rename_mode_label": {"tr": "Yeniden Adlandırma Modu:", "en": "Rename Mode:", "ja": "リネームモード：", "zh": "重命名模式："},
    "rename_mode_none": {"tr": "Hiçbiri (isme dokunma, sadece trigger word çek)", "en": "None (don't touch names, only fetch trigger words)", "ja": "なし（名前は変更せず、トリガーワードのみ取得）", "zh": "无（不修改文件名，仅获取触发词）"},
    "rename_mode_meaningless": {"tr": "Sadece Anlamsız İsimler", "en": "Meaningless Names Only", "ja": "意味のない名前のみ", "zh": "仅无意义的文件名"},
    "rename_mode_all": {"tr": "Civitai Adından Farklı Olan Tümü", "en": "All That Differ From Civitai Title", "ja": "Civitaiのタイトルと異なるすべて", "zh": "所有与 Civitai 标题不同的文件"},
    "switch_fill_trigger": {"tr": "Eksik Trigger Word'leri Doldur (Civitai/örnek görsellerden)", "en": "Fill Missing Trigger Words (from Civitai / sample images)", "ja": "不足しているトリガーワードを補完（Civitai／サンプル画像から）", "zh": "补全缺失的触发词（来自 Civitai／示例图片）"},
    "log_name_from_file": {"tr": "  🗂️ Civitai verisi yok; isim dosyanın kendi içinden alındı: {name}", "en": "  🗂️ No Civitai data; name taken from the file's own metadata: {name}", "ja": "  🗂️ Civitaiのデータなし。ファイル内のメタデータから名前を取得: {name}", "zh": "  🗂️ 没有 Civitai 数据；名称取自文件自带的元数据：{name}"},
    "log_trigger_from_file": {"tr": "  🗂️ Trigger dosyanın eğitim etiketlerinden çıkarıldı: {words}", "en": "  🗂️ Trigger inferred from the file's training tags: {words}", "ja": "  🗂️ ファイル内の学習タグからトリガーを推測: {words}", "zh": "  🗂️ 从文件内的训练标签推断出触发词：{words}"},
    "log_example_written": {"tr": "  📝 Örnek prompt notlara yazıldı: {text}", "en": "  📝 Example prompt saved to notes: {text}", "ja": "  📝 サンプルプロンプトをメモに保存: {text}", "zh": "  📝 示例提示词已写入备注：{text}"},
    "switch_add_version": {"tr": "Sürüm adını dosya adına ekle (v2.0 gibi; aynı modelin sürümleri çakışmasın)", "en": "Add the version to the file name (e.g. v2.0, so versions of one model don't collide)", "ja": "バージョン名をファイル名に追加（v2.0 など。同一モデルの版が衝突しないように）", "zh": "在文件名中加入版本号（如 v2.0，避免同一模型的版本冲突）"},
    "switch_example_prompt": {"tr": "Uzun açıklamayı + örnek görselleri tek bir örnek prompt'a çevirip LoRA notlarına yaz", "en": "Condense the long description + sample images into one example prompt in the LoRA notes", "ja": "長い説明＋サンプル画像を1つのサンプルプロンプトにまとめてLoRAのメモに保存", "zh": "将冗长的说明＋示例图片浓缩为一条示例提示词并写入 LoRA 备注"},
    "switch_use_samples": {"tr": "Örnek görsellerden de çıkarım yap (sadece eksik/tek kelimelik trigger'lara dokunur)", "en": "Also infer from sample images (only touches missing/single-word triggers)", "ja": "サンプル画像からも推測する（不足している/単語のみのトリガーにのみ作用）", "zh": "同时从示例图片中推断（仅影响缺失或单词触发词）"},
    "btn_start_rename": {"tr": "▶ Yeniden Adlandır & Trigger Doldur", "en": "▶ Rename & Fill Triggers", "ja": "▶ リネーム＆トリガー補完を開始", "zh": "▶ 开始重命名并填充触发词"},

    "dup_info_text": {
        "tr": "Aynı dosya içeriğine (hash) sahip LoRA'ları bulur. Her grupta hangisinin tutulacağına şu sırayla karar verir: yanında Civitai bilgisi (.civitai.info) olan, ismi anlamlı olan, en sığ klasördeki. Diğerleri, ilişkili TÜM dosyalarıyla (.civitai.info, önizleme görselleri, .json vb.) birlikte çöp klasörüne taşınır — kalıcı silinmez. Ayrıca çift önizlemeleri de temizler: modelin xxx.preview.* (png/jpg/webp/mp4...) dosyası varsa, aynı isimli düz xxx.png/jpg... kopyaları 'Önizleme Kopyaları' klasörüne taşınır; tek başına duran düz görsel xxx.preview.* adına çevrilir.",
        "en": "Finds LoRAs with identical file content (hash). In each group, decides which copy to keep in this order: the one with Civitai metadata (.civitai.info) next to it, the one with a meaningful filename, the one in the shallowest folder. The others are moved to the trash folder along with ALL their related files (.civitai.info, preview images, .json, etc.) - nothing is permanently deleted. It also cleans duplicate previews: when a model has a name.preview.* (png/jpg/webp/mp4...), any plain name.png/jpg/... copy is moved to a 'Preview Duplicates' folder; a lone plain image is renamed to name.preview.*.",
        "ja": "同一のファイル内容（ハッシュ）を持つLoRAを検出します。各グループで、次の順序でどのコピーを残すかを決定します：Civitaiメタデータ（.civitai.info）が付随しているもの、意味のあるファイル名のもの、最も浅いフォルダにあるもの。それ以外はすべての関連ファイル（.civitai.info、プレビュー画像、.jsonなど）とともにゴミ箱フォルダへ移動されます - 完全に削除されることはありません。また重複プレビューも整理します：name.preview.*（png/jpg/webp/mp4など）がある場合、通常の name.png/jpg などのコピーは「重複プレビュー」フォルダへ移動し、単独の通常画像は name.preview.* に名前変更します。",
        "zh": "查找文件内容完全相同（哈希值相同）的 LoRA。在每组中，按以下顺序决定保留哪个副本：附带 Civitai 元数据（.civitai.info）的、文件名有意义的、位于最浅文件夹中的。其余的连同所有相关文件（.civitai.info、预览图片、.json 等）一起移动到回收站文件夹——不会被永久删除。同时会清理重复预览图：当模型已有 name.preview.*（png/jpg/webp/mp4 等）时，多余的 name.png/jpg 等副本会移到“重复预览图”文件夹；仅有普通图片时会改名为 name.preview.*。",
    },
    "btn_start_duplicate": {"tr": "▶ Kopyaları Bul & Temizle", "en": "▶ Find & Clean Duplicates", "ja": "▶ 重複を検出してクリーンアップ", "zh": "▶ 查找并清理重复文件"},

    "folder_dup_previews": {"tr": "Önizleme Kopyaları", "en": "Preview Duplicates", "ja": "重複プレビュー", "zh": "重复预览图"},
    "log_prev_scan": {"tr": "[Önizleme] Çift önizlemeler taranıyor (xxx.preview.* asıl kabul edilir)...", "en": "[Preview] Scanning duplicate previews (xxx.preview.* is the canonical one)...", "ja": "[プレビュー] 重複プレビューをスキャン中（xxx.preview.* を正とします）...", "zh": "[预览] 正在扫描重复预览图（以 xxx.preview.* 为准）..."},
    "log_prev_dup_moved": {"tr": "   [🖼️] Çift önizleme taşındı: {file}", "en": "   [🖼️] Duplicate preview moved: {file}", "ja": "   [🖼️] 重複プレビューを移動: {file}", "zh": "   [🖼️] 已移动重复预览图：{file}"},
    "log_prev_normalized": {"tr": "   [🏷️] Önizleme standart ada çevrildi: {old} -> {new}", "en": "   [🏷️] Preview renamed to the standard name: {old} -> {new}", "ja": "   [🏷️] プレビューを標準名に変更: {old} -> {new}", "zh": "   [🏷️] 预览图已改为标准名称：{old} -> {new}"},
    "log_dup_hashing": {"tr": "[Hash] Tüm dosyalar taranıyor...", "en": "[Hash] Scanning all files...", "ja": "[ハッシュ] すべてのファイルをスキャン中...", "zh": "[哈希] 正在扫描所有文件..."},
    "log_dup_groups_found": {"tr": "[Bilgi] {count} adet kopya grubu bulundu.", "en": "[Info] Found {count} duplicate group(s).", "ja": "[情報] {count}件の重複グループが見つかりました。", "zh": "[信息] 找到 {count} 个重复组。"},
    "log_dup_group": {"tr": "   [🧬] Tutulan: {kept} — {count} kopya taşınıyor...", "en": "   [🧬] Kept: {kept} — moving {count} duplicate(s)...", "ja": "   [🧬] 保持：{kept} — {count}件の重複を移動中...", "zh": "   [🧬] 保留：{kept} — 正在移动 {count} 个重复文件..."},

    "summary_text_duplicate": {
        "tr": "✅ İşlem Başarıyla Tamamlandı!\n\n🧬 Bulunan Kopya Grubu: {groups}\n🗑️ Taşınan Kopya Dosya: {moved}\n🖼️ Taşınan Kopya Önizleme: {prev}\n🏷️ .preview Adına Çevrilen Önizleme: {fixed}\n🧹 Silinen Boş Klasör: {empty}",
        "en": "✅ Operation Completed Successfully!\n\n🧬 Duplicate Groups Found: {groups}\n🗑️ Duplicate Files Moved: {moved}\n🖼️ Duplicate Previews Moved: {prev}\n🏷️ Previews Renamed to .preview: {fixed}\n🧹 Empty Folders Deleted: {empty}",
        "ja": "✅ 処理が正常に完了しました！\n\n🧬 検出された重複グループ数：{groups}\n🗑️ 移動された重複ファイル数：{moved}\n🖼️ 移動された重複プレビュー数：{prev}\n🏷️ .preview 名に変更されたプレビュー数：{fixed}\n🧹 削除された空フォルダ数：{empty}",
        "zh": "✅ 操作已成功完成！\n\n🧬 找到的重复组数：{groups}\n🗑️ 已移动的重复文件数：{moved}\n🖼️ 已移动的重复预览图数：{prev}\n🏷️ 已改名为 .preview 的预览数：{fixed}\n🧹 已删除的空文件夹数：{empty}",
    },

    "log_rename_meaningless_skip": {"tr": "   [Atlandı] İsim zaten anlamlı görünüyor.", "en": "   [Skipped] Name already looks meaningful.", "ja": "   [スキップ] 名前は既に意味があるようです。", "zh": "   [已跳过] 文件名看起来已经有意义。"},
    "log_renamed_files": {"tr": "   [🏷️] Yeniden adlandırıldı: {old} -> {new}", "en": "   [🏷️] Renamed: {old} -> {new}", "ja": "   [🏷️] 名前変更：{old} -> {new}", "zh": "   [🏷️] 已重命名：{old} -> {new}"},
    "log_trigger_from_api": {"tr": "   [🔑] Trigger word(ler) Civitai'den alındı: {words}", "en": "   [🔑] Trigger word(s) fetched from Civitai: {words}", "ja": "   [🔑] Civitaiからトリガーワードを取得：{words}", "zh": "   [🔑] 已从 Civitai 获取触发词：{words}"},
    "log_trigger_from_description": {"tr": "   [🔑] Model açıklamasından bulundu: {words}", "en": "   [🔑] Found in the model description: {words}", "ja": "   [🔑] モデルの説明文から検出：{words}", "zh": "   [🔑] 在模型描述中找到：{words}"},
    "log_trigger_extracted": {"tr": "   [🔑] Örnek görsellerden çıkarıldı: {words}", "en": "   [🔑] Extracted from sample images: {words}", "ja": "   [🔑] サンプル画像から抽出：{words}", "zh": "   [🔑] 已从示例图片中提取：{words}"},
    "log_trigger_none_found": {"tr": "   [–] Trigger word bulunamadı (örnek görsel/veri yetersiz).", "en": "   [–] No trigger word could be found (insufficient sample data).", "ja": "   [–] トリガーワードが見つかりませんでした（サンプルデータ不足）。", "zh": "   [–] 未能找到触发词（示例数据不足）。"},
    "log_trigger_already": {"tr": "   [–] Trigger word zaten yeterli (2+ kelime), dokunulmadı.", "en": "   [–] Trigger word already sufficient (2+ words), left untouched.", "ja": "   [–] トリガーワードは既に十分です（2単語以上）、変更していません。", "zh": "   [–] 触发词已经足够（2个以上单词），未作改动。"},
    "log_trigger_augmented": {"tr": "   [🔑] '{original}' tek başına yetersiz, yanına eklendi: {added}", "en": "   [🔑] '{original}' alone was likely too weak, added alongside it: {added}", "ja": "   [🔑] '{original}' 単体では弱い可能性があるため、併記しました：{added}", "zh": "   [🔑] 仅 '{original}' 可能不够，已一并添加：{added}"},
    "log_trigger_single_kept": {"tr": "   [–] Tek kelimelik trigger ('{word}') için genişletilmiş hâli bulunamadı, dokunulmadı.", "en": "   [–] Could not find an expanded form for the single-word trigger ('{word}'), left as is.", "ja": "   [–] 単語のみのトリガー（'{word}'）の展開形が見つからなかったため、そのままにしました。", "zh": "   [–] 未能找到单词触发词（'{word}'）的展开形式，保持不变。"},
    "log_no_metadata": {"tr": "   [!] Civitai verisi bulunamadı, atlandı.", "en": "   [!] No Civitai data found, skipped.", "ja": "   [!] Civitaiのデータが見つからないためスキップしました。", "zh": "   [!] 未找到 Civitai 数据，已跳过。"},

    "summary_text_rename": {
        "tr": "✅ İşlem Başarıyla Tamamlandı!\n\n🏷️ Yeniden Adlandırılan Model: {renamed}\n🔑 Trigger Word Dolduruldu: {triggers}",
        "en": "✅ Operation Completed Successfully!\n\n🏷️ Models Renamed: {renamed}\n🔑 Trigger Words Filled: {triggers}",
        "ja": "✅ 処理が正常に完了しました！\n\n🏷️ 名前変更されたモデル数：{renamed}\n🔑 トリガーワードを補完した数：{triggers}",
        "zh": "✅ 操作已成功完成！\n\n🏷️ 已重命名的模型数：{renamed}\n🔑 已补全触发词的数量：{triggers}",
    },

    # Log / status
    "status_label_prefix": {"tr": "Canlı İşlem Kaydı - Durum:", "en": "Live Process Log - Status:", "ja": "リアルタイム処理ログ - 状態：", "zh": "实时处理日志 - 状态："},
    "status_waiting": {"tr": "Bekliyor", "en": "Waiting", "ja": "待機中", "zh": "等待中"},
    "btn_save_log": {"tr": "💾 Logu Kaydet", "en": "💾 Save Log", "ja": "💾 ログを保存", "zh": "💾 保存日志"},
    "log_save_failed": {"tr": "Log dosyası kaydedilemedi.", "en": "Could not save the log file.", "ja": "ログファイルを保存できませんでした。", "zh": "无法保存日志文件。"},
    "status_running": {"tr": "İşlem Yapılıyor...", "en": "Processing...", "ja": "処理中...", "zh": "处理中..."},
    "btn_stop": {"tr": "⏹ Durdur", "en": "⏹ Stop", "ja": "⏹ 停止", "zh": "⏹ 停止"},
    "status_stopping": {"tr": "Durduruluyor… (geçerli dosya bitince)", "en": "Stopping… (after the current file)", "ja": "停止中…（現在のファイルの後）", "zh": "正在停止…（当前文件完成后）"},
    "status_stopped": {"tr": "Durduruldu.", "en": "Stopped.", "ja": "停止しました。", "zh": "已停止。"},
    "log_stopped": {"tr": "⏹ İşlem kullanıcı tarafından durduruldu. Şimdiye kadar yapılanlar korundu.", "en": "⏹ Stopped by the user. Everything done so far has been kept.", "ja": "⏹ ユーザーにより停止されました。ここまでの処理結果は保持されます。", "zh": "⏹ 已被用户停止。此前完成的操作均已保留。"},
    "status_done": {"tr": "Tamamlandı!", "en": "Completed!", "ja": "完了しました！", "zh": "已完成！"},
    "log_ready": {
        "tr": "Sistem Hazır. Ayarlarınız otomatik olarak hatırlanır.\nKonsept, Arkaplan ve Poz ayırma modülü devrede.",
        "en": "System Ready. Your settings are remembered automatically.\nThe Concept, Background and Poses separation module is active.",
        "ja": "システム準備完了。設定は自動的に保存されます。\nコンセプト・背景・ポーズの分類モジュールが有効です。",
        "zh": "系统就绪。您的设置将自动保存。\n已启用概念、背景与姿势分类模块。",
    },
    "log_system_started": {"tr": "=== SİSTEM BAŞLADI ({mode}) ===", "en": "=== SYSTEM STARTED ({mode}) ===", "ja": "=== システム開始（{mode}）===", "zh": "=== 系统已启动（{mode}）==="},
    "log_total_models": {"tr": "[Bilgi] Toplam {count} model tespit edildi.", "en": "[Info] {count} models detected in total.", "ja": "[情報] 合計{count}個のモデルが検出されました。", "zh": "[信息] 共检测到 {count} 个模型。"},
    "log_model": {"tr": "[Model] {file}", "en": "[Model] {file}", "ja": "[モデル] {file}", "zh": "[模型] {file}"},
    "log_hash_reading": {"tr": "   [Hash] Okunuyor...", "en": "   [Hash] Reading...", "ja": "   [ハッシュ] 読み込み中...", "zh": "   [哈希] 正在读取..."},
    "log_api_saved": {"tr": "   [+] Veriler JSON olarak kaydedildi.", "en": "   [+] Data saved as JSON.", "ja": "   [+] データをJSONとして保存しました。", "zh": "   [+] 数据已保存为 JSON。"},
    "log_base_from_filename": {"tr": "   [🔎] Taban model dosya adından anlaşıldı: {base}", "en": "   [🔎] Base model inferred from the file name: {base}", "ja": "   [🔎] ファイル名からベースモデルを推定: {base}", "zh": "   [🔎] 已从文件名推断基础模型：{base}"},
    "log_api_retry": {"tr": "   [⏳] Civitai {status} döndürdü (yoğunluk/sınır). {wait} sn sonra yeniden denenecek...", "en": "   [⏳] Civitai returned {status} (busy/rate limit). Retrying in {wait}s...", "ja": "   [⏳] Civitaiが {status} を返しました（混雑/制限）。{wait}秒後に再試行します...", "zh": "   [⏳] Civitai 返回 {status}（繁忙/限流）。{wait} 秒后重试..."},
    "log_base_unknown_kept": {"tr": "   [↩️] Taban model belirlenemedi; dosya bulunduğu yerde bırakıldı (ana klasöre taşınmadı).", "en": "   [↩️] Base model could not be determined; the file was left where it is (not moved to the root).", "ja": "   [↩️] ベースモデルを特定できませんでした。ファイルは元の場所に残しました（ルートへは移動しません）。", "zh": "   [↩️] 无法确定基础模型；文件保留在原位置（未移动到根目录）。"},
    "log_api_failed": {"tr": "   [!] API bağlantısı kurulamadı.", "en": "   [!] Could not connect to the API.", "ja": "   [!] APIに接続できませんでした。", "zh": "   [!] 无法连接到 API。"},
    "log_api_failed_detail": {
        "tr": "   [!] API isteği başarısız: {status}. (404 ise dosya muhtemelen Civitai'deki kayıttan sonra değiştirilmiş/hash'i farklı; başka bir hata koduysa ağ/civitai.red erişim sorunu olabilir.)",
        "en": "   [!] API request failed: {status}. (If 404, the file's hash likely doesn't match Civitai's record anymore - e.g. it was modified after downloading; other codes usually mean a network/civitai.red access issue.)",
        "ja": "   [!] APIリクエストが失敗しました：{status}。（404の場合、ファイルのハッシュがCivitaiの記録と一致しなくなっている可能性があります - 例えばダウンロード後に変更された場合。それ以外のコードは通常ネットワークまたはcivitai.redへのアクセス問題です。）",
        "zh": "   [!] API 请求失败：{status}。（如果是 404，说明该文件的哈希值可能与 Civitai 记录的不再匹配——例如下载后被修改过；其他状态码通常意味着网络或 civitai.red 访问问题。）",
    },
    "log_no_model_id": {
        "tr": "   [–] Model ID bulunamadı, açıklama metni sorgulanamıyor.",
        "en": "   [–] No model ID available, can't look up the description text.",
        "ja": "   [–] モデルIDが見つからないため、説明文を取得できません。",
        "zh": "   [–] 未找到模型 ID，无法查询描述文本。",
    },
    "log_cover_downloaded": {"tr": "   [+] Kapak indirildi.", "en": "   [+] Cover image downloaded.", "ja": "   [+] カバー画像をダウンロードしました。", "zh": "   [+] 封面图片已下载。"},
    "log_cover_failed": {"tr": "   [!] Kapak indirilemedi (bağlantı hatası ya da geçersiz görsel).", "en": "   [!] Could not download cover image (connection error or invalid image).", "ja": "   [!] カバー画像をダウンロードできませんでした（接続エラーまたは無効な画像）。", "zh": "   [!] 无法下载封面图片（连接错误或图片无效）。"},
    "log_cover_blocked": {
        "tr": "   [!] Kapak resmi indirilemedi: gelen veri geçerli bir görsel değil. Görsel CDN'i (imagecache.civitai.com) ağınızda engelleniyor olabilir - civitai.red yalnızca ana siteyi/API'yi kapsıyor, görsel sunucusunu kapsamayabilir.",
        "en": "   [!] Cover image download failed: the response wasn't a valid image. Your network may be blocking Civitai's image CDN (imagecache.civitai.com) - civitai.red only mirrors the main site/API, not necessarily the image server.",
        "ja": "   [!] カバー画像のダウンロードに失敗しました：応答が有効な画像ではありません。ネットワークがCivitaiの画像CDN（imagecache.civitai.com）をブロックしている可能性があります - civitai.redは本サイト/APIのみをミラーしており、画像サーバーはカバーしていない場合があります。",
        "zh": "   [!] 封面图片下载失败：返回内容不是有效图片。您的网络可能屏蔽了 Civitai 的图片 CDN（imagecache.civitai.com）——civitai.red 只镜像了主站/API，未必包含图片服务器。",
    },
    "log_extracting_rating": {"tr": "   [Ayıklanıyor] Puan: {rating}/5", "en": "   [Extracting] Rating: {rating}/5", "ja": "   [除外中] 評価：{rating}/5", "zh": "   [正在移除] 评分：{rating}/5"},
    "log_folder_error": {"tr": "   [HATA] Klasör oluşturulamadı!", "en": "   [ERROR] Could not create folder!", "ja": "   [エラー] フォルダを作成できませんでした！", "zh": "   [错误] 无法创建文件夹！"},
    "log_skipped_exists": {"tr": "   [Atlandı] Hedefte '{file}' zaten var.", "en": "   [Skipped] '{file}' already exists at destination.", "ja": "   [スキップ] '{file}' は既に移動先に存在します。", "zh": "   [已跳过] 目标位置已存在 '{file}'。"},
    "log_renamed": {"tr": "   [Yeniden Adlandırıldı] -> {file}", "en": "   [Renamed] -> {file}", "ja": "   [名前変更済み] -> {file}", "zh": "   [已重命名] -> {file}"},
    "log_moved": {"tr": "   [->] Taşındı: {folder}", "en": "   [->] Moved to: {folder}", "ja": "   [->] 移動先：{folder}", "zh": "   [->] 已移动至：{folder}"},
    "log_move_failed": {"tr": "   [HATA] Taşınamadı!", "en": "   [ERROR] Could not move!", "ja": "   [エラー] 移動できませんでした！", "zh": "   [错误] 移动失败！"},
    "log_empty_folders": {"tr": "[Süpürge] {count} adet boş klasör silindi.", "en": "[Sweep] {count} empty folder(s) deleted.", "ja": "[お掃除] {count}個の空フォルダを削除しました。", "zh": "[清理] 已删除 {count} 个空文件夹。"},
    "log_summary_title": {"tr": "=== ÖZET RAPOR ===", "en": "=== SUMMARY REPORT ===", "ja": "=== 概要レポート ===", "zh": "=== 汇总报告 ==="},

    "summary_text": {
        "tr": "✅ İşlem Başarıyla Tamamlandı!\n\n📦 Düzenlenen/Taşınan Model: {moved}\n🗑️ Ayıklanan (Çöpe Giden) Model: {extracted}\n🧹 Silinen Boş Klasör Sayısı: {empty}\n\nHatalı kategoriler temizlendi, kütüphaneniz aslına döndü!",
        "en": "✅ Operation Completed Successfully!\n\n📦 Organized/Moved Models: {moved}\n🗑️ Extracted (Trashed) Models: {extracted}\n🧹 Empty Folders Deleted: {empty}\n\nMisplaced categories were cleaned up, your library is back in order!",
        "ja": "✅ 処理が正常に完了しました！\n\n📦 整理・移動されたモデル数：{moved}\n🗑️ 除外（ゴミ箱行き）されたモデル数：{extracted}\n🧹 削除された空フォルダ数：{empty}\n\n誤ったカテゴリーが整理され、ライブラリが元通りになりました！",
        "zh": "✅ 操作已成功完成！\n\n📦 已整理/移动的模型数：{moved}\n🗑️ 已移除（移至回收站）的模型数：{extracted}\n🧹 已删除的空文件夹数：{empty}\n\n错误分类已清理，您的模型库已恢复整洁！",
    },

    "dialog_warning_title": {"tr": "Hata", "en": "Warning", "ja": "警告", "zh": "警告"},
    "dialog_warning_no_folder": {"tr": "Lütfen düzenlenecek klasörü seçin!", "en": "Please select the folder to organize!", "ja": "整理するフォルダを選択してください！", "zh": "请选择要整理的文件夹！"},
    "dialog_warning_no_scan_trash": {"tr": "Lütfen taranacak ve çöp klasörünü seçin!", "en": "Please select the scan folder and the trash folder!", "ja": "スキャンフォルダとゴミ箱フォルダの両方を選択してください！", "zh": "请选择扫描文件夹和回收站文件夹！"},
    "dialog_report_title": {"tr": "İşlem Raporu", "en": "Operation Report", "ja": "処理レポート", "zh": "操作报告"},

    "unknown_base": {"tr": "BilinmeyenTaban", "en": "UnknownBase", "ja": "不明なベース", "zh": "未知基础模型"},
    "unknown_creator": {"tr": "BilinmeyenYaratici", "en": "UnknownCreator", "ja": "不明な作成者", "zh": "未知创作者"},
    "category_concept": {"tr": "Konsept", "en": "Concept", "ja": "コンセプト", "zh": "概念"},
    "category_background": {"tr": "Arkaplan", "en": "Background", "ja": "背景", "zh": "背景"},
    "category_pose": {"tr": "Poz", "en": "Poses", "ja": "ポーズ", "zh": "姿势"},
    "folder_old_versions": {"tr": "Eski_Surumler", "en": "Old_Versions", "ja": "古いバージョン", "zh": "旧版本"},
    "folder_low_rated": {"tr": "Dusuk_Puanlilar", "en": "Low_Rated", "ja": "低評価", "zh": "低评分"},
    "folder_duplicates": {"tr": "Kopyalar", "en": "Duplicates", "ja": "重複ファイル", "zh": "重复文件"},

    "mode_checkpoint": {"tr": "checkpoint", "en": "checkpoint", "ja": "checkpoint", "zh": "checkpoint"},
    "mode_lora": {"tr": "lora", "en": "lora", "ja": "lora", "zh": "lora"},
    "mode_clean": {"tr": "temizle", "en": "clean", "ja": "clean", "zh": "clean"},
}


def t(key: str, lang: str = "tr", **kwargs) -> str:
    """Return the translated string for `key` in `lang`, formatted with kwargs."""
    entry = TRANSLATIONS.get(key)
    if entry is None:
        return key
    text = entry.get(lang, entry.get("en", entry.get("tr", key)))
    if kwargs:
        try:
            return text.format(**kwargs)
        except Exception:
            return text
    return text
