import sys; sys.path.insert(0,'_src/qa3_images')
import style_v5 as s5, make_batch_pics as m
m.render=s5.render5; m.TOK='pic5'
m.do_render()
import patch_pages; patch_pages.run(m.S,m.ART,m.page,m.adir,m.bn,m.TOK)
