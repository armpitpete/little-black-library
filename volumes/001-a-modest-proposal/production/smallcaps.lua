function Str(el)
  local map = {
    IRELAND = "Ireland",
    LAPLANDERS = "Laplanders",
    TOPINAMBOO = "Topinamboo",
    ENGLAND = "England"
  }
  for source, display in pairs(map) do
    local start, finish = el.text:find(source, 1, true)
    if start then
      local out = {}
      local before = el.text:sub(1, start - 1)
      local after = el.text:sub(finish + 1)
      if before ~= "" then table.insert(out, pandoc.Str(before)) end
      table.insert(out, pandoc.RawInline("latex", "\\textsc{" .. display .. "}"))
      if after ~= "" then table.insert(out, pandoc.Str(after)) end
      return out
    end
  end
end