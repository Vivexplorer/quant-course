import{t as e}from"./address.V8gNcCbX.js";import{t}from"./react.DQwbazD8.js";import{r as n}from"./runner.DXLys99F.js";import{n as r,r as i,t as a}from"./Shell.tYMXBAyF.js";import{t as o}from"./useClock.B07KE7ZP.js";import{t as s}from"./jsx-runtime.CgW-TI1f.js";var c=t(),l=s(),u={high:`prices = [100, 104, 102, 107]
high = prices[0]
worst = 0
for price in prices:
    if price > high:
        high = price
    fall = round(price / high - 1, 3)
    if fall < worst:
        worst = fall
print(high, worst)`,call:`def value(shares, price):
    total = shares * price
    return total

total = 7
a = value(10, 50)
b = value(a, 2)
print(total, a, b)`,alias:`monday = [100, 200]
tuesday = monday
tuesday.append(300)
safe = monday.copy()
safe.append(999)
print(monday)
print(safe)`};function d(){let[t,s]=c.useState(`high`),[d,f]=c.useState(u.high),[p,m]=c.useState(null),[h,g]=c.useState(null),[_,v]=c.useState(0),[y,b]=c.useState(!1),x=o(()=>!p||_>=p.length-1?!1:(v(_+1),!0),700),S=(e,t)=>{x.stop(),f(e),s(t),m(null),g(null),v(0)},C=async()=>{b(!0),g(null);try{let t=await fetch(e(`/stepper.py`)).then(e=>{if(!e.ok)throw Error(`stepper.py is missing`);return e.text()}),r=[],i=await n(`${t}
_record(${JSON.stringify(d)})`,void 0,e=>{e.type===`out`&&r.push(e.text)});if(i.type===`error`)g(i.kind===`LoadFailed`?`Python could not load. Press Record to try again.`:i.message);else{let e=r.join(`
`).split(`
`).filter(Boolean).map(e=>JSON.parse(e)),t=e.pop();m(e),g(t.error),v(0)}}catch(e){g(`The program could not be recorded: ${String(e)}`)}b(!1)},w=p?.[_],T=_>0&&p?.[_-1]?.where===w?.where?p[_-1].names:{},E=d.split(`
`);return l.jsx(r,{...p?.length?{clock:{...x,step:()=>{x.stop(),v(Math.min(p.length-1,_+1))},reset:()=>{x.stop(),v(0)}}}:{},controls:l.jsxs(l.Fragment,{children:[l.jsx(a,{label:`Program`,options:[[`high`,`A running high`],[`call`,`Calling a function`],[`alias`,`Two names, one list`],[`own`,`Your own`]],value:t,onChange:e=>S(e===`own`?d:u[e],e)}),p?.length?l.jsx(i,{label:`Step`,min:0,max:p.length-1,step:1,value:_,show:`${_+1} of ${p.length}`,onChange:e=>{x.stop(),v(e)}}):l.jsx(`button`,{type:`button`,className:`primary`,disabled:y||!d.trim(),onClick:()=>void C(),children:y?`Recording`:`Record the program`})]}),view:p?l.jsxs(l.Fragment,{children:[l.jsx(`ol`,{className:`listing`,children:E.map((e,t)=>l.jsx(`li`,{"data-now":w?.line===t+1||void 0,children:l.jsx(`code`,{children:e||` `})},t))}),l.jsx(`button`,{type:`button`,className:`quiet`,onClick:()=>S(d,`own`),children:`Edit the program`})]}):l.jsxs(`label`,{className:`editor`,children:[l.jsx(`span`,{children:`Program`}),l.jsx(`textarea`,{spellCheck:!1,rows:12,value:d,onChange:e=>S(e.target.value,`own`)})]}),side:l.jsxs(l.Fragment,{children:[h&&l.jsx(`p`,{className:`bad`,role:`status`,children:h}),w?l.jsxs(l.Fragment,{children:[l.jsx(`h3`,{children:w.where===`<module>`?`Names in the program`:`Names inside ${w.where}`}),l.jsx(`table`,{className:`result`,children:l.jsx(`tbody`,{children:Object.entries(w.names).map(([e,t])=>l.jsxs(`tr`,{"data-new":T[e]!==t||void 0,children:[l.jsx(`td`,{children:e}),l.jsx(`td`,{children:l.jsx(`code`,{children:t})})]},e))})}),!Object.keys(w.names).length&&l.jsx(`p`,{className:`muted`,children:`None yet.`}),l.jsx(`p`,{className:`small`,children:w.event===`return`?w.where===`<module>`?`The program has ended.`:`The function is handing back its result.`:`Line ${w.line} is about to run.`}),l.jsx(`h3`,{children:`Printed`}),l.jsx(`pre`,{children:w.out||`Nothing yet`})]}):!h&&l.jsx(`p`,{children:`Press Record. Python runs the program and keeps what every name held at each line. Then you can walk through it, forwards and back.`})]})})}export{d as default};