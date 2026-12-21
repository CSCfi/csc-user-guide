// Disable shortcut key s for search as it messes with assistive technology apparently
document.onkeydown = function (event) {
  if (event.key == "s" && !document.activeElement.classList.contains('md-search__input')) {
    event.preventDefault();
    event.stopPropagation();
  }
};

// The branch 'getCookie("cookieconsent_status") == "allow"' was removed
function fix_youtube() {
  var frames = document.getElementsByTagName('iframe');

  for (var idx = 0; idx < frames.length; idx++) {
    frames[idx].scrolling = "no"
    s_url = frames[idx].srcdoc.split('/');

    if (!s_url[2].includes('youtube')) {
      frames[idx].src = frames[idx].srcdoc;
      frames[idx].removeAttribute("srcdoc");
      return true;
    }

    if (s_url.length == 1) {
      youtube_id = frames[idx].srcdoc;
    }
    else {
      id_index = 1 + s_url.findIndex(a => a == "embed");
      youtube_id = s_url[id_index];
    }

    youtube_link = `https://www.youtube.com/watch?v=${youtube_id}`
    youtube_embed_link = `https://www.youtube.com/embed/${youtube_id}`
    logo_w = frames[idx].width / 8;
    logo_h = frames[idx].height / 8;

    var content = `
              <style>
              .top {
                  position: absolute;
                  left: calc(50% - ${logo_w / 2}px);
                  top: calc(50% - ${logo_h / 2}px);
                  z-index: 1;
              }
              </style>
              <a href=${youtube_link} target="_blank"><img src=https://img.youtube.com/vi/${youtube_id}/0.jpg width=${frames[idx].width} height=${frames[idx].height} ></a>
              <a href=${youtube_link} target="_blank"><img class="top" width=${logo_w} src=https://www.pngkit.com/png/full/2-21145_youtube-logo-transparent-png-pictures-transparent-background-youtube.png></a>
          `
    frames[idx].srcdoc = content
  }
}

window.addEventListener('load', fix_youtube);

// CSC Quick Reference modal (see overrides/partials/quick-reference-dialog.html).
// Open it with a link to #csc-quick-reference, e.g.
// [Show CSC Quick Reference](#csc-quick-reference){ .md-button }
function openQuickReference() {
  var dialog = document.getElementById("csc-quick-reference");
  if (dialog && !dialog.open) {
    dialog.showModal();
  }
}

document.addEventListener("click", function (event) {
  var link = event.target.closest && event.target.closest('a[href="#csc-quick-reference"]');
  if (link) {
    event.preventDefault();
    openQuickReference();
    return;
  }
  // A click on the backdrop lands on the dialog element itself, but so does
  // a click on its padding, so close only when outside the dialog's box.
  var dialog = event.target;
  if (dialog.id === "csc-quick-reference" && dialog.open) {
    var box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right ||
        event.clientY < box.top || event.clientY > box.bottom) {
      dialog.close();
    }
  }
});
