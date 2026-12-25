"""Copyright (C) 2026 no-yoshimatsu. SPDX-License-Identifier: AGPL-3.0-only.

TEST5: load a guarded copy through the host's ordinary JavaScript HTML loader.
The upstream bundle/CSS and host file serving routes are not overwritten.
Support ordinary and Neo PAIO targets; bridge only the verified Neo mismatch.
"""
import functools
import hashlib
import html
import json
import os
import re
from pathlib import Path

MARKER = "fneoHiddenColorPickerScrollTest5"
TARGET_FOLDERS = ("sd-webui-prompt-all-in-one-neo", "sd-webui-prompt-all-in-one")
_runtime = {}
_identifier = r"[A-Za-z_$][A-Za-z0-9_$]*"
_creation = re.compile(
    r'createPopper\(' + _identifier + r'\.value,' + _identifier
    + r'\.value,\{placement:"auto",modifiers:\['
    + r'(?=\{name:"offset",options:\{offset:\[0,8\]\}\},'
    + r'\{name:"flip",options:\{allowedAutoPlacements:\["top","bottom","left","right"\],rootBoundary:"viewport"\}\})'
)
_modifier = (
    '{name:"eventListeners",effect:function ' + MARKER + '(e){'
    'var s=e.state,i=e.instance,p=s.elements.popper,'
    'v=p.ownerDocument.defaultView,'
    'a=Array.from(new Set(s.scrollParents.reference.concat(s.scrollParents.popper))),'
    'o={passive:true},u=function fneoVisibleColorPickerScrollTest5(){'
    'if(p.isConnected&&p.style.display!=="none")i.update()};'
    'a.forEach(function(t){t.addEventListener("scroll",u,o)});'
    'v.addEventListener("resize",u,o);return function(){'
    'a.forEach(function(t){t.removeEventListener("scroll",u,o)});'
    'v.removeEventListener("resize",u,o)}}},'
)



_STORAGE_GUARD = 'var fneoColorCacheTest5=new Map(),fneoColorHistoryStoreTest5;\nwindow.__fneoPromptColorStorageFix5={build:"test5",derivedCache:"memory",historyMode:"persistent",historyFallbacks:0};\nfunction fneoMemoColorTest5(key,compute){if(fneoColorCacheTest5.has(key))return fneoColorCacheTest5.get(key);var value=compute();if(fneoColorCacheTest5.size>=256)fneoColorCacheTest5.delete(fneoColorCacheTest5.keys().next().value);fneoColorCacheTest5.set(key,value);return value}\nfunction fneoHistoryStorageTest5(storage){\n if(fneoColorHistoryStoreTest5)return fneoColorHistoryStoreTest5;\n var memory=null,fallback=!storage;\n function mark(){fallback=true;window.__fneoPromptColorStorageFix5.historyMode="page-memory";window.__fneoPromptColorStorageFix5.historyFallbacks++}\n if(fallback)mark();\n fneoColorHistoryStoreTest5={\n  getItem:function(key){if(key!=="color-history")return null;if(!fallback)try{memory=storage.getItem(key)}catch(error){mark()}return memory},\n  setItem:function(key,value){if(key!=="color-history")return;memory=String(value);if(!fallback)try{storage.setItem(key,memory)}catch(error){mark()}},\n  removeItem:function(key){if(key!=="color-history")return;memory=null;if(!fallback)try{storage.removeItem(key)}catch(error){mark()}}\n };\n return fneoColorHistoryStoreTest5;\n}\n'
_STORAGE_REPLACEMENTS = [('fitterInputColor(_n,Cn="rgba(0,0,0,0)"){let $n="fitterInputColor:"+_n+":"+Cn;return localStorage[$n]?localStorage[$n]:!_n||_n===""||_n==="default"||_n==="none"||_n==="null"||_n==="undefined"||_n==="false"||_n==="true"||!tinycolor(_n).isValid()?(localStorage[$n]=Cn,Cn):(localStorage[$n]=_n,_n)}', 'fitterInputColor(_n,Cn="rgba(0,0,0,0)"){return fneoMemoColorTest5("fitterInputColor:"+_n+":"+Cn,()=>!_n||_n===""||_n==="default"||_n==="none"||_n==="null"||_n==="undefined"||_n==="false"||_n==="true"||!tinycolor(_n).isValid()?Cn:_n)}'), ('isColorTransparent(_n){let Cn="isColorTransparent:"+_n;if(localStorage[Cn])return localStorage[Cn]==="true";let $n=tinycolor(_n).getAlpha()===0;return localStorage[Cn]=$n,$n}', 'isColorTransparent(_n){return fneoMemoColorTest5("isColorTransparent:"+_n,()=>tinycolor(_n).getAlpha()===0)}'), ('function useLocalStorage(_n,Cn,$n={}){const{window:Nn=defaultWindow}=$n;return useStorage(_n,Cn,Nn==null?void 0:Nn.localStorage,$n)}', 'function useLocalStorage(_n,Cn,$n={}){const{window:Nn=defaultWindow}=$n;if(_n==="color-history"){var storage;try{storage=Nn==null?void 0:Nn.localStorage}catch(error){}return useStorage(_n,Cn,fneoHistoryStorageTest5(storage),$n)}return useStorage(_n,Cn,Nn==null?void 0:Nn.localStorage,$n)}')]

def apply_storage_guard(text):
    raw=text.encode("utf-8")
    allowed=KNOWN_ORDINARY_BUNDLE_SHA256 | KNOWN_NEO_BUNDLE_SHA256
    if hashlib.sha256(raw).hexdigest() not in allowed:
        raise ValueError("color storage guard declined: unverified source bundle")
    for old, new in _STORAGE_REPLACEMENTS:
        if text.count(old) != 1:
            raise ValueError("color storage guard declined: expected one source fragment")
        text=text.replace(old,new,1)
    opening='(function(){"use strict";'
    if text.count(opening) != 1:
        raise ValueError("color storage guard declined: source wrapper mismatch")
    return text.replace(opening,opening+_STORAGE_GUARD,1)

def transform_bundle(data):
    text = data.decode("utf-8")
    if "fneoHiddenColorPickerScrollTest" in text:
        raise ValueError("bundle already contains a color-scroll patch")
    if "import(" in text or "import.meta" in text or "document.currentScript" in text:
        raise ValueError("bundle may depend on its original script location")
    text = apply_storage_guard(text)
    matches = list(_creation.finditer(text))
    if len(matches) != 1:
        raise ValueError("expected one known ColorPicker creation fragment")
    match = matches[0]
    if 'name:"ColorPicker"' not in text[max(0, match.start() - 6000):match.start()]:
        raise ValueError("ColorPicker component context did not match")
    tail = text[match.end():match.end() + 6000]
    if 'ref:"pickerRef"' not in tail or '[[vShow,' not in tail:
        raise ValueError("inline v-show popup context did not match")
    return (text[:match.end()] + _modifier + text[match.end():]).encode("utf-8")


# These inspected Neo bundles retain the same six scope mismatches against
# KNOWN_CSS_SHA256. No bridge is applied to an unfamiliar bundle or stylesheet.
KNOWN_NEO_BUNDLE_SHA256 = {
    "47235e258f6f64bf5a9c2790dcbd18b7f5fb007f1a386ddab4cd1560866afbf4",  # 2412df29, CRLF
    "5495b37d533d3cafe756ac36abaf934a9fe74151e40ea21d3a276a86a3fcb71f",  # acb891a6, LF
    "44853129401f242f4e0f8ea701ac05d85c02128482898411308035611f6ab6aa",  # acb891a6, CRLF
}
KNOWN_CSS_SHA256 = "bf86041a5375b21f63fec1bcc4a4c937a9bd40ff702be49b09e6fefa01c2e3f6"
STYLE_SCOPE_MAP = {
    "data-v-058e5db2": "data-v-7f0cdcdf",  # Board / saturation
    "data-v-f6f511ec": "data-v-7334ac20",  # Display / color inputs
    "data-v-0d5bef46": "data-v-48e3c224",  # FkColorPicker
    "data-v-33636434": "data-v-2611d66c",  # ChromeColorPicker
    "data-v-1e7e32e5": "data-v-c4d6d6ea",  # GradientColorPicker
    "data-v-11de56b7": "data-v-354ca836",  # ColorPicker / clickable swatch
}


def build_style_bridge(bundle, css):
    if (hashlib.sha256(bundle).hexdigest() not in KNOWN_NEO_BUNDLE_SHA256
            or hashlib.sha256(css.replace(b"\r\n", b"\n")).hexdigest() != KNOWN_CSS_SHA256):
        raise ValueError("CSS bridge declined: unverified bundle/CSS pair")
    source = css.decode("utf-8")
    rules = list(re.finditer(r"([^{}]+)\{([^{}]*)\}", source))
    if "".join(rule.group(0) for rule in rules).strip() != source.strip():
        raise ValueError("CSS bridge declined: unsupported stylesheet structure")
    mapped = []
    seen = set()
    for rule in rules:
        selector = rule.group(1)
        matched = False
        for old, new in STYLE_SCOPE_MAP.items():
            if "[" + old + "]" in selector:
                selector = selector.replace("[" + old + "]", "[" + new + "]")
                seen.add(old)
                matched = True
        if matched:
            mapped.append(selector + "{" + rule.group(2) + "}")
    if seen != set(STYLE_SCOPE_MAP):
        raise ValueError("CSS bridge declined: required selectors missing")
    header = ("/* Generated from the user's installed vue3-colorpicker.css. "
              "Only six verified component scope identifiers are mapped. "
              "Upstream MIT styles; original declarations retained. */\n")
    return (header + "\n".join(mapped) + "\n").encode("utf-8")



# The uploaded ordinary version already has matching component CSS. Recognize
# its inspected raw/LF pair, but do not add Neo scope substitutions to it.
KNOWN_ORDINARY_BUNDLE_SHA256 = {
    "9fb79808c1e1455dbff62de186c53e76296bfffe1f02734d187a188485b9f759",
    "d2acf2ff75a86d5f1d162c9da221cf875de741bfaba1c72a0cf84787f579d6e5",
}


def inspect_style_mode(bundle, css):
    if (hashlib.sha256(bundle).hexdigest() in KNOWN_ORDINARY_BUNDLE_SHA256
            and hashlib.sha256(css.replace(b"\r\n", b"\n")).hexdigest() == KNOWN_CSS_SHA256):
        scopes = set(STYLE_SCOPE_MAP)
        if not all(scope.encode() in bundle and ("[" + scope + "]").encode() in css for scope in scopes):
            raise ValueError("ordinary ColorPicker scope checks failed")
        return "already-matched", None
    return "bridged", build_style_bridge(bundle, css)


def select_target(extensions_root):
    targets = [extensions_root / folder / "javascript" / "main.entry.js"
               for folder in TARGET_FOLDERS
               if (extensions_root / folder / "javascript" / "main.entry.js").is_file()]
    if len(targets) != 1:
        raise ValueError("expected one installed ordinary or Neo PAIO target; found " + str(len(targets)))
    return targets[0]

def loaded_notice(source_sha256, target_folder, style_mode):
    metadata = json.dumps({"build": "test5", "loaded": True,
        "targetFolder": target_folder, "sourceSha256": source_sha256,
        "styleMode": style_mode, "styleBridgePrepared": style_mode == "bridged"},
        separators=(",", ":"))
    # Keep the existing diagnostic marker; routine startup needs no screen notice.
    return ('\n;(()=>{window.__fneoPromptColorScrollFix5=' + metadata + ';})();\n').encode("utf-8")


def attach_html_loader(module, target, served, served_css=None):
    """Replace exactly one script URL, leaving the host's normal routes intact."""
    original = getattr(module, "javascript_html", None)
    webpath = getattr(module, "webpath", None)
    if not callable(original) or not callable(webpath):
        raise ValueError("supported JavaScript HTML loader absent")
    if any(getattr(original, "_fneo_color_scroll_test" + str(version), False)
           for version in (1, 2, 3, 4, 5)):
        raise ValueError("loader already installed")

    @functools.wraps(original)
    def javascript_html():
        head = original()
        old = 'src="' + webpath(str(target)) + '"'
        if head.count(old) != 1:
            print("[FNEO Color Scroll TEST5] inactive: expected one upstream script tag")
            return head
        new = 'src="' + webpath(str(served)) + '"'
        result = head.replace(old, new, 1)
        if served_css is not None:
            url = html.escape(webpath(str(served_css)), quote=True)
            result += ('\n<link id="fneo-color-picker-scope-test5" '
                       'rel="stylesheet" href="' + url + '">\n')
        print("[FNEO Color Scroll TEST5] prepared: replacement script URL selected")
        return result

    javascript_html._fneo_color_scroll_test5 = True
    module.javascript_html = javascript_html
    return original, javascript_html


def restore_loader():
    module = _runtime.get("module")
    if module is not None and module.javascript_html is _runtime.get("wrapper"):
        module.javascript_html = _runtime["original"]
    _runtime.clear()


def install_loader():
    restore_loader()
    try:
        from modules import ui_gradio_extensions
        root = Path(__file__).resolve().parents[1]
        target = select_target(root.parent)
        target_folder = target.parent.parent.name
        original_data = target.read_bytes()
        source_hash = hashlib.sha256(original_data).hexdigest()
        transformed = transform_bundle(original_data)
        directory = root / "runtime"
        directory.mkdir(exist_ok=True)
        served_css = None
        style_mode = "unverified"
        try:
            css_target = target.parent.parent / "styles" / "vue3-colorpicker.css"
            style_mode, bridge = inspect_style_mode(original_data, css_target.read_bytes())
            if bridge is not None:
                served_css = directory / "prompt-color-style-test5.css"
                css_staging = directory / "prompt-color-style-test5.tmp"
                css_staging.write_bytes(bridge)
                os.replace(css_staging, served_css)
                print("[FNEO Color Scroll TEST5] Neo CSS bridge prepared: six component scopes")
            else:
                print("[FNEO Color Scroll TEST5] ordinary ColorPicker CSS already matches")
        except (OSError, UnicodeError, ValueError) as error:
            print("[FNEO Color Scroll TEST5] CSS bridge inactive:", str(error))
        data = transformed + loaded_notice(source_hash, target_folder, style_mode)
        served = directory / "prompt-color-scroll-test5.entry.js"
        staging = directory / "prompt-color-scroll-test5.entry.tmp"
        staging.write_bytes(data)
        os.replace(staging, served)
        original, wrapper = attach_html_loader(ui_gradio_extensions, target, served, served_css)
        _runtime.update(module=ui_gradio_extensions, original=original, wrapper=wrapper,
                        target=target, served=served, served_css=served_css, source_sha256=source_hash,
                        target_folder=target_folder, style_mode=style_mode)
    except (ImportError, OSError, UnicodeError, ValueError) as error:
        print("[FNEO Color Scroll TEST5] inactive:", str(error))


try:
    from modules import script_callbacks
except ImportError:
    script_callbacks = None
if script_callbacks is not None:
    script_callbacks.on_before_ui(install_loader)
    unload = getattr(script_callbacks, "on_script_unloaded", None)
    if callable(unload):
        unload(restore_loader)
