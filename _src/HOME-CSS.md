# Homepage CSS (assets/style.home.css)

The homepage loads `assets/style.home.css`, a pruned and minified copy of `assets/style.css`
(342 KB -> ~107 KB), so the page renders faster. Other pages still load `style.css`.

Rebuild after changing `assets/style.css`, `index.html` or any `assets/*.js` that adds classes:

    npm i purgecss clean-css   # in a scratch folder
    NODE_PATH=<scratch>/node_modules node _src/build_home_css.js          # writes assets/style.home.css
    NODE_PATH=<scratch>/node_modules node -e "const C=require('clean-css'),fs=require('fs');fs.writeFileSync('assets/style.home.css',new C({level:1}).minify(fs.readFileSync('assets/style.home.css','utf8')).styles)"

Then bump `style.home.css?v=` in index.html and check the homepage (mobile and desktop, menu and search open).
