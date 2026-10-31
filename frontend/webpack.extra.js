// What the SPLENT preset does not set for this feature: the fonts' licences,
// the Apache License 2.0 of Roboto Slab and the SIL Open Font License of
// Roboto and Oswald, served beside the font files the build copies from
// their @fontsource packages (assets/css/fonts.css names them), as the
// licences ask of every copy of the fonts.
const CopyPlugin = require("copy-webpack-plugin");

const FONTS = ["roboto-slab", "roboto", "oswald"];

module.exports = {
  plugins: [
    new CopyPlugin({
      patterns: FONTS.map((font) => ({
        from: `node_modules/@fontsource/${font}/LICENSE`,
        to: `assets/${font}.LICENSE.txt`,
        toType: "file",
      })),
    }),
  ],
};
