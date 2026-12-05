-- https://github.com/mfussenegger/nvim-lint
local lint = require("lint")

-- selene reads selene.toml and its std from the cwd only, so lint from the
-- project root and skip projects without a config.
vim.api.nvim_create_autocmd({ "BufReadPost", "BufWritePost", "InsertLeave" }, {
	group = vim.api.nvim_create_augroup("Lint", { clear = true }),
	pattern = "*.lua",
	callback = function(args)
		local root = vim.fs.root(args.buf, "selene.toml")
		if root then
			lint.try_lint("selene", { cwd = root })
		end
	end,
})
