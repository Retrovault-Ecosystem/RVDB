from engine.loader import load_entities
from engine.graph import build_graph
from build.builder import build_bundle


def test_fceumm_source_relationships_and_scoped_evidence(tmp_path):
    entities=load_entities();nodes={e.id:e.data for e in entities}
    assert nodes['core.fceumm']['name']=='FCEUmm'
    assert nodes['platform.nintendo.nes']['relationships']['supports_core']==['core.mesen','core.fceumm']
    assert 'core.fceumm' in nodes['frontend.retroarch']['relationships']['launches_core']
    claim=nodes['compatibility.core.fceumm.platform.nintendo.nes']
    assert claim['subject']=='core.fceumm' and claim['platform']=='platform.nintendo.nes'
    assert claim['playability']=='playable' and 'version' not in claim
    assert len(claim['evidence'])==3
    for evidence in claim['evidence']:
        assert evidence['checked_at']=='2026-10-10'
        assert evidence['url'].startswith('https://') and evidence['notes']
    assert 'Famicom Disk System' in claim['notes'] and 'outside this claim' in claim['notes']
    first=tmp_path/'first.json';second=tmp_path/'second.json'
    build_bundle(build_graph(entities),first)
    build_bundle(build_graph(list(reversed(entities))),second)
    assert first.read_bytes()==second.read_bytes()
