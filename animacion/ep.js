const v=new URLSearchParams(location.search).get('v');await import('./'+v+'.js');
