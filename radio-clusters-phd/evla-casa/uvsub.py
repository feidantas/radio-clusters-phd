cluster='0217+70E'

print 'doing ft'
	
ft(vis=[cluster+'-040716SA.MS',cluster+'-150716SA.MS',cluster+'160716SA.MS'], \
	field='1', \
	spw='', \
	model='', \
	nterms='1', \
	complist='0217_auto5.cl', \
	incremental=False, \
	usescratch=True)

print 'doing uvsub'

uvsub(vis=[cluster+'-040716SA.MS',cluster+'-150716SA.MS',cluster+'160716SA.MS'], \
	reverse=False)

print 'cleaning without taper'

clean(vis=[cluster+'-040716SA.MS',cluster+'-150716SA.MS',cluster+'160716SA.MS'], \
	imagename=cluster+'uvsub_notaper', \
	outerlierfile='', \
	field='1', \
	spw='', \
	selectdata=True, \
	niter='5000', \
	imsize='512', \
	cell='15arcsec', \
	usescratch=True)

print 'cleaning with taper'

clean(vis=[cluster+'-040716SA.MS',cluster+'-150716SA.MS',cluster+'160716SA.MS'], \
	imagename=cluster+'uvsub_taper', \
	outerlierfile='', \
	field='1', \
	spw='', \
	selectdata=True, \
	niter='5000', \
	imsize='512', \
	cell='15arcsec', \
	uvtaper=True, \
	outertaper='12arcsec', \
	usescratch=True)

print 'preqs>seqs'
