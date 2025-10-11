(() => {
    var g = t => {
        let e = document.querySelector('a[hreflang="' + t + '"]');
        e && (window.location.href = e.href + window.location.search + window.location.hash)
    }, u = () => {
        let t = document.getElementsByTagName("html")[0]?.getAttribute("lang"), e = localStorage.getItem("lang");
        if (t === e) return;
        if (e) {
            g(e);
            return
        }
        let s = new Set;
        document.querySelectorAll("a[hreflang]").forEach(a => s.add(a.getAttribute("hreflang")));
        for (let a of navigator.languages) {
            let c = a.split("-");
            for (let o = c.length; o > 0; o--) {
                let n = c.slice(0, o).join("-");
                if (t.startsWith(n)) return;
                if (s.has(n)) {
                    g(n);
                    return
                }
            }
        }
    }, m = () => {
        let t = document.getElementsByClassName("searchable");
        for (let e of t) {
            let s = document.createElement("input");
            s.type = "text", s.placeholder = e.dataset.placeholder, s.addEventListener("input", c => {
                let o = c.target.value.toLowerCase();
                for (let n = 0; n < e.children.length; n++) {
                    let r = e.children[n];
                    r.style.display = "none", r.innerText.toLowerCase().includes(o) && (r.style.display = "block")
                }
            });
            let a = document.createElement("div");
            a.className = "search", a.append(s), e.parentNode.insertBefore(a, e)
        }
    }, f = t => {
        let e = document.getElementsByClassName("country");
        if (e.length > 0) {
            let s = new Intl.DisplayNames(t, {type: "region"}), a = new Intl.DisplayNames("en", {type: "region"});
            for (let c of e) {
                let o = c.innerText;
                try {
                    let n = s.of(o);
                    n && (c.innerText = n);
                    let r = a.of(o);
                    if (r && r !== n) {
                        let i = document.createElement("span");
                        i.append(`${o} ${r}`), i.classList.add("searchonly"), c.append(i)
                    }
                } catch (n) {
                    console.error(`Failed to load country name for ${o}:`, n)
                }
            }
        }
    }, h = t => {
        let e = document.getElementsByClassName("inLanguage");
        if (e.length > 0) {
            let s = new Intl.DisplayNames(t, {type: "language"});
            for (let a of e) {
                let [c, o] = a.innerText.split(" ");
                a.innerText = c + " " + s.of(o)
            }
        }
    }, l = t => {
        try {
            t()
        } catch (e) {
            console.error(e)
        }
    }, d = () => {
        l(() => u()), l(() => m());
        let t = document.getElementsByTagName("html")[0]?.getAttribute("lang") ?? navigator?.language ?? "en";
        l(() => f(t)), l(() => h(t))
    };
    document.readyState !== "loading" ? d() : document.addEventListener("DOMContentLoaded", d);
})();
