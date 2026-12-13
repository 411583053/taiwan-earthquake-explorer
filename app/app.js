const status=document.querySelector('#data-status');
const count=document.querySelector('#record-count');
fetch('../data/processed/summary.json')
  .then(response=>{if(!response.ok)throw new Error(`Summary request failed: ${response.status}`);return response.json()})
  .then(data=>{
    if(data.status!=='ready'||!Number.isFinite(data.record_count))throw new Error('Summary is not ready');
    count.textContent=Number(data.record_count).toLocaleString('zh-TW');
    status.textContent=`中央氣象署歷史地震目錄整理結果｜${data.period.start}–${data.period.end}`;
  })
  .catch(error=>{
    status.textContent='目前無法載入資料摘要；圖表仍顯示已產生的研究資料。請以本機 HTTP 伺服器開啟網站。';
    console.error('Earthquake summary could not be loaded:',error);
  });
