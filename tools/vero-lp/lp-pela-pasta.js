/*
 * Vero — identifica a LP pelo endereço em que ela foi publicada.
 *
 * O gerador (tools/gerar-html-completo.py) embute este trecho logo depois de window.VERO_LP e antes do
 * vero-rastreio.js do CRM. Assim o mesmo arquivo serve em qualquer pasta da hospedagem, e o lead chega ao CRM
 * dizendo de qual página veio, sem configurar nada:
 *
 *   veroconsorciosbr.com.br/                          → identificador padrão da LP (ex.: consorcios)
 *   veroconsorciosbr.com.br/planejamento/             → planejamento
 *   lp.veroconsorciosbr.com.br/troca-facil/           → troca-facil
 *   lp.veroconsorciosbr.com.br/afiliados/joao-silva/  → afiliados-joao-silva
 *   veroconsorciosbr.com.br/lp-troca-facil.html       → troca-facil (arquivo solto: sem o "lp-" e o ".html")
 *
 * Aberta do computador (file://), fica o identificador padrão. O identificador segue a regra do CRM: letras
 * minúsculas sem acento, números e hífen, até 40 caracteres. A área (consorcio, planejamento, seguros,
 * investimentos) continua a da LP.
 */
(function (cfg) {
  'use strict';
  if (!cfg || !/^https?:$/.test(location.protocol)) return;
  try {
    var path = decodeURIComponent(location.pathname || '/');
    var solto = /\.html?$/i.test(path) && !/(^|\/)index\.html?$/i.test(path);
    var p = path.replace(/(^|\/)index\.html?$/i, '$1').replace(/\.html?$/i, '').replace(/^\/+|\/+$/g, '');
    if (solto && p.indexOf('/') < 0) p = p.replace(/^lp-/i, '');
    if (p.normalize) p = p.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    p = p.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40).replace(/-+$/, '');
    if (p) cfg.lp = p;
  } catch (e) { /* endereço fora do padrão: fica o identificador padrão */ }
})(window.VERO_LP);
