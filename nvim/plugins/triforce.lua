require("triforce").setup({})

vim.keymap.set("n", "<leader>tr", function()
	require("triforce").show_profile()
end, { desc = "Triforce profile" })
