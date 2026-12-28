export function review(matrix) {
  if (
    !Array.isArray(matrix) ||
    matrix.length < 2 ||
    matrix.length > 10001 ||
    !Array.isArray(matrix[0]) ||
    !matrix[0].length ||
    matrix[0].length > 200 ||
    matrix.length * matrix[0].length > 300000 ||
    matrix.some(
      (row) =>
        !Array.isArray(row) ||
        row.length !== matrix[0].length ||
        row.some((v) => typeof v !== "string"),
    )
  )
    throw Error(
      "Use a header and 1–10,000 equal-width text rows, up to 200 columns and 300,000 cells.",
    );
  const issues = [],
    rows = matrix.map((row) => row.slice());
  function flag(i, j, code, fixed = false) {
    issues.push({ row: i + 1, column: j + 1, code, fixed });
  }
  const keys = rows[0].map((v, j) => {
    const clean = v.trim();
    if (clean !== v) {
      flag(0, j, "header_spaces", true);
      rows[0][j] = clean;
    }
    return clean.toLowerCase();
  });
  if (keys.includes("") || new Set(keys).size !== keys.length)
    throw Error("Use unique, nonempty column names.");
  const skus = keys.flatMap((k, j) =>
    ["sku", "variant sku"].includes(k) ? [j] : [],
  );
  if (skus.length !== 1)
    throw Error("Include exactly one SKU or Variant SKU column.");
  const sku = skus[0],
    counts = new Map();
  for (const row of rows.slice(1)) {
    const id = row[sku].trim();
    counts.set(id, (counts.get(id) || 0) + 1);
  }
  rows.slice(1).forEach((row, index) =>
    row.forEach((raw, j) => {
      const i = index + 1,
        k = keys[j],
        v = raw.trim();
      if (j === sku) {
        if (!v) flag(i, j, "missing_sku");
        else if (counts.get(v) > 1) flag(i, j, "duplicate_sku");
        if (v !== raw) flag(i, j, "sku_spaces");
      }
      if (
        [
          "title",
          "name",
          "price",
          "regular price",
          "variant price",
          "image src",
          "images",
        ].includes(k) &&
        v !== raw
      ) {
        row[j] = v;
        flag(i, j, "outer_spaces", true);
      }
      if (["title", "name"].includes(k) && !v) flag(i, j, "check_title");
      if (
        ["price", "regular price", "variant price"].includes(k) &&
        !/^\d+(\.\d+)?$/.test(v)
      )
        flag(i, j, "check_price");
      if (
        ["image src", "images"].includes(k) &&
        v &&
        v
          .split(/,\s*/)
          .some((url) => !/^https?:\/\/[^\s/]+(?:\/\S*)?$/i.test(url))
      )
        flag(i, j, "check_image");
      if (/^[=+@-]/.test(v)) flag(i, j, "formula_risk");
    }),
  );
  return { rows, issues };
}
