/*
 * Odysseus zh-CN overlay — runtime UI translation (Simplified Chinese).
 * GENERATED FILE is zh-CN.js. Edit THIS template, then rebuild:
 *     cd C:\Users\david\odysseus\static\js && py -3.12 build-zh.py
 * Disable at runtime:  localStorage.setItem('odysseusZh','off')  then reload.
 * Re-enable:           localStorage.removeItem('odysseusZh')     then reload.
 */
(function () {
  'use strict';
  try { if (localStorage.getItem('odysseusZh') === 'off') return; } catch (e) {}

  // Dictionary is inlined by build-zh.py (non-ASCII escaped, so no encoding risk).
  var DICT = __DICT__;

  // NEVER translate inside these: live conversation, code, editable fields, icons.
  var SKIP = '#chat-history,.chat-history,pre,code,kbd,samp,script,style,noscript,svg,template,[contenteditable=""],[contenteditable="true"],.cm-editor,.CodeMirror,.no-i18n';
  var ATTRS = ['placeholder', 'title', 'aria-label', 'alt'];

  function tr(s) {
    if (s == null) return null;
    s = '' + s;
    var k = s.trim();
    if (!k) return null;
    var v = DICT[k];
    if (v == null) return null;
    var lead = (s.match(/^\s*/) || [''])[0];
    var trail = (s.match(/\s*$/) || [''])[0];
    return lead + v + trail;
  }

  function skip(el) { return !!(el && el.closest && el.closest(SKIP)); }

  function doText(node) {
    if (!node || node.nodeType !== 3) return;
    if (skip(node.parentElement)) return;
    var v = tr(node.nodeValue);
    if (v !== null && v !== node.nodeValue) node.nodeValue = v;
  }

  function doAttrs(el) {
    if (!el || el.nodeType !== 1 || skip(el)) return;
    for (var i = 0; i < ATTRS.length; i++) {
      if (!el.hasAttribute(ATTRS[i])) continue;
      var v = tr(el.getAttribute(ATTRS[i]));
      if (v !== null) el.setAttribute(ATTRS[i], v);
    }
  }

  function walk(root) {
    if (!root) return;
    if (root.nodeType === 3) { doText(root); return; }
    if (root.nodeType !== 1 || skip(root)) return;
    doAttrs(root);
    var els = root.querySelectorAll ? root.querySelectorAll('*') : [];
    for (var i = 0; i < els.length; i++) doAttrs(els[i]);
    var tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null, false);
    var list = [], n;
    while ((n = tw.nextNode())) list.push(n);
    for (var j = 0; j < list.length; j++) doText(list[j]);
  }

  var pending = [], scheduled = false;
  function flush() {
    scheduled = false;
    var items = pending; pending = [];
    for (var i = 0; i < items.length; i++) { try { walk(items[i]); } catch (e) {} }
  }
  function queue(node) {
    pending.push(node);
    if (!scheduled) { scheduled = true; (window.requestAnimationFrame || window.setTimeout)(flush, 16); }
  }

  function boot() {
    try { walk(document.body); } catch (e) {}
    try { var t = tr(document.title); if (t) document.title = t; } catch (e) {}
    try {
      var mo = new MutationObserver(function (muts) {
        for (var i = 0; i < muts.length; i++) {
          var m = muts[i];
          if (m.type === 'childList') {
            if (skip(m.target)) continue;
            for (var j = 0; j < m.addedNodes.length; j++) queue(m.addedNodes[j]);
          } else if (m.type === 'characterData') {
            if (!skip(m.target.parentElement)) queue(m.target);
          } else {
            if (!skip(m.target)) queue(m.target);
          }
        }
      });
      mo.observe(document.body, {
        childList: true, subtree: true, characterData: true,
        attributes: true, attributeFilter: ATTRS
      });
    } catch (e) {}
    try { window.__odysseusZh = { dict: DICT, retranslate: function () { walk(document.body); } }; } catch (e) {}
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot, { once: true });
  } else { boot(); }
})();
