import React, {useState} from 'react';

export default function App(){
  const [file, setFile] = useState(null);
  const [site, setSite] = useState('site_A');
  const [result, setResult] = useState(null);

  const upload = async ()=>{
    if(!file) return alert('اختر ملف');
    const fd = new FormData();
    fd.append('site', site);
    fd.append('file', file);
    const res = await fetch('/upload', {method:'POST', body: fd});
    const data = await res.json();
    setResult(data);
  }

  return (
    <div style={{padding:20, fontFamily: 'Arial'}}>
      <h1>رفع ورقة الحضور</h1>
      <div>
        <label>الموقع: </label>
        <select value={site} onChange={e=>setSite(e.target.value)}>
          <option value="site_A">موقع A</option>
          <option value="site_B">موقع B</option>
        </select>
      </div>
      <div style={{marginTop:10}}>
        <input type="file" onChange={e=>setFile(e.target.files[0])} accept="image/*" />
        <button onClick={upload} style={{marginLeft:10}}>ارفع</button>
      </div>

      {result && (
        <pre style={{marginTop:20, background:'#f3f3f3', padding:10}}>{JSON.stringify(result, null, 2)}</pre>
      )}
    </div>
  )
}
