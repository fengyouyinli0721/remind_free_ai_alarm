# 每日签到提醒

Windows 无声桌面弹窗，每天上午 11:00（电脑本地时间）提醒领取星驰和 OpenMinds 的每日签到奖励。提醒在当前用户登录时显示，窗口位于主屏幕右下角，并展示 `图片库` 中的原创蜡笔画。

## 安装

运行 `scripts/install-reminder.ps1` 会检查隐藏界面并为当前用户注册每日任务。任务使用这台电脑已安装的 `pythonw.exe` 和 Tkinter 显示提醒，不需要新增安装或修改 PowerShell 执行策略，也不会出现本项目未签名 `.exe` 的发布者提示。

```powershell
.\scripts\install-reminder.ps1
```

任务名为 `ReminderFreeAiAlarm-DailyCheckin`。仅当前用户登录时显示；错过提醒时允许 Windows 在恢复可运行状态后补发。程序无需常驻，不自动打开签到网站。请保留仓库所在目录，移动后需重新运行安装脚本。

卸载定时提醒：运行 `scripts/remove-reminder.ps1`。图片和程序源代码会保留在仓库中。

弹窗不会播放声音；点击「知道了」或右上角关闭按钮即可关闭。窗口靠近屏幕右下角，使用 `图片库/dragon-girl-original-crayon.png`。

`图片库` 保存本次生成的全部三张图。弹窗固定使用原创蜡笔图；另外两张作为备选保留。

## 不弹窗验证

下面的命令在隐藏窗口中检查图片和文字，不显示提醒窗口：

```powershell
python reminder.py --check
```
