-- Application bindings.
o.bind("SUPER + RETURN", "Terminal", { andros = "terminal" })
o.bind("SUPER + ALT + RETURN", "Tmux", { andros = "terminal-tmux" })
o.bind("SUPER + SHIFT + RETURN", "Browser", { andros = "browser" })
o.bind("SUPER + SHIFT + F", "File manager", { andros = "nautilus" })
o.bind("SUPER + ALT + SHIFT + F", "File manager (cwd)", { andros = "nautilus-cwd" })
o.bind("SUPER + SHIFT + B", "Browser", { andros = "browser" })
o.bind("SUPER + SHIFT + ALT + B", "Browser (private)", { andros = "browser --private" })
o.bind("SUPER + SHIFT + M", "Music", { andros = "or-focus spotify" })
o.bind("SUPER + SHIFT + N", "Editor", { andros = "editor" })
o.bind("SUPER + SHIFT + D", "Docker", { tui = "lazydocker" })
o.bind("SUPER + SHIFT + O", "Obsidian", { launch = "obsidian", focus = "^obsidian$" })

-- Web app bindings.
o.bind("SUPER + SHIFT + A", "ChatGPT", { webapp = "https://chatgpt.com" })
o.bind("SUPER + SHIFT + Y", "YouTube", { webapp = "https://youtube.com/" })
o.bind("SUPER + SHIFT + ALT + G", "WhatsApp", { webapp = "https://web.whatsapp.com/", focus = true })
o.bind("SUPER + SHIFT + G", "GitHub", { webapp = "https://github.com/" })

-- Add extra bindings below.
-- o.bind("SUPER + SHIFT + R", "SSH", "alacritty -e ssh your-server")

-- Overwrite existing bindings with hl.unbind() first if needed.
-- hl.unbind("SUPER + SPACE")
-- o.bind("SUPER + SPACE", "AndrOS menu", "andros-menu")

-- Logitech MX Keys examples:
-- o.bind("SUPER + SHIFT + S", nil, "andros-capture-screenshot")
-- o.bind("SUPER + PERIOD", nil, { andros = "walker -m symbols" })
