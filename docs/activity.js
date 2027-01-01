'use strict'
// Keep the repository timeline distinct from the reviewed package version.
const Activity = (() => {
  const kinds={release:'Release',preview:'Preview',commit:'Commit'}
  const escape = v => String(v).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
  const events=(p,kind='')=>Object.keys(kinds)
    .filter(k=>(!kind||kind==='any'||kind===k)&&p[k+'_date'])
    .map(k=>({kind:kinds[k],label:p[k+'_label'],url:p[k+'_url'],date:p[k+'_date']}))
    .sort((a,b)=>b.date.localeCompare(a.date))
  const links=(p,kind='')=>{
    const values=events(p,kind)
    return values.map(e=>`<a href="${escape(e.url)}">${e.kind} · ${escape(e.label)} ↗</a><small>${escape(e.date.slice(0,16).replace('T',' '))} UTC</small>`).join('')||
      (p.activity_available?'No event observed':'History unavailable')
  }
  const review=p=>p.source_2027?`<div class="update-note"><a href="${escape(p.source_2027)}">${escape(p.area_2027)} · Jan 2027 ↗</a> ${escape(p.change_2027)}<details><summary>What to test</summary>${escape(p.check_2027)}</details></div>`:''
  return {events,links,review}
})()
