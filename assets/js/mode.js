// before the first paint, so a visitor who chose dark never sees a white flash
try{if(localStorage.getItem('mode')==='dark')document.documentElement.dataset.mode='dark'}catch{}
