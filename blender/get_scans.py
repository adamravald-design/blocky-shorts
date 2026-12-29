# Fetches the free scanned rock, ground and sky (Poly Haven, CC0): python get_scans.py <folder>/   Then: python dem.py <folder>/ teton 43.741 -110.802 13 2 (public height data)
import json,os,sys,subprocess,concurrent.futures as cf
D=sys.argv[1]
def cu(u,o,t=90):
    os.makedirs(os.path.dirname(o),exist_ok=True)
    if os.path.exists(o) and os.path.getsize(o): return
    subprocess.run(['curl','-s','-f','-m',str(t),'-A','asset-client/1.0',u,'-o',o])
def one(q):
    kind,a,res=q.split(':'); j=D+'_j/'+a+'.json'; cu('https://api.polyhaven.com/files/'+a,j); f=json.load(open(j)); L=[]
    if kind=='m': g=f['gltf'][res]['gltf']; L=[(g['url'],a+'.gltf')]+[(v['url'],k) for k,v in g['include'].items()]
    elif kind=='t':
        for k in('Diffuse','nor_gl','Rough','Displacement'):
            if k in f: L.append((f[k][res]['jpg']['url'],k+'.jpg'))
    else: L=[(f['hdri'][res]['hdr']['url'],a+'.hdr')]
    for u,o in L:
        assert '..' not in o; cu(u,D+a+'/'+o)
    return a,sum(os.path.getsize(os.path.join(r,x)) for r,_,fs in os.walk(D+a) for x in fs)//1000
LIST='''m:namaqualand_cliff_02:2k m:namaqualand_cliff_01:2k m:rock_face_01:2k m:boulder_01:1k m:namaqualand_boulder_05:1k t:brown_mud_dry:2k t:dirt:2k t:snow_02:2k t:clay_roof_tiles_02:1k t:plastered_wall_04:1k t:brown_planks_09:1k t:aerial_rocks_02:2k t:rock_face_03:2k t:large_sandstone_blocks_01:2k h:qwantani_puresky:2k t:road_damaged:2k t:worn_asphalt:2k t:rusty_metal_02:1k t:rusty_painted_metal:1k t:forest_floor:2k t:brown_mud_leaves_01:2k m:fern_02:1k m:grass_medium_01:1k t:castle_brick_broken_06:1k t:grey_roof_tiles_02:1k m:dry_branches_medium_01:1k t:dry_ground_rocks:2k t:forest_leaves_04:2k t:gravelly_sand:2k m:island_tree_01:1k m:island_tree_02:1k m:namaqualand_boulder_02:1k m:namaqualand_boulder_04:1k m:namaqualand_stones_01:1k m:searsia_burchellii:1k m:shrub_04:1k m:wild_rooibos_bush:1k'''.split()
with cf.ThreadPoolExecutor(12) as ex:
    for r in ex.map(lambda q:(lambda:one(q))() ,LIST): print(*r)
