"""Art picks for Morning Meeting Week 17 / Spark Week 9. Every key is optional: build_light.py falls back by icon.
K2 images come from _build/k2-toolkit/assets/img (Lee, Tee and classmates)."""
K2 = {
    1: dict(hello='mm_circle', goal=['ff_hero', 'gm_breathe', 'gm_words'], share='ft_bump', A='gm_words', B='gm_hands', practice=['tee_overwhelmed', 'malik_fists', 'kiara_shout']),
    2: dict(hello='class_breathe', goal=['bb_belly', 'tee_frustrated', 'bb_blow'], share='sw_take', A='bb_belly', B='sw_grab', practice=['bb_belly', 'tee_frustrated', 'cc_breathe']),
    3: dict(hello='talk', goal=['gm_breathe', 'sw_words', 'sw_sorry'], share='sw_cut', A='sw_words', B='kiara_shout', practice=['ft_sorry', 'ball', 'sw_stop']),
    4: dict(hello='gm_hero', goal=['fistbump', 'to_corner', 'c_grownup'], share='ball', A='diego_teacher', B='malik_fists', practice=['fistbump', 'to_corner', 'c_grownup']),
}
WYR = {
    'k1': (('4 big breaths', '4 respiraciones profundas'), ('Squeeze, let go', 'Aprieta y suelta')),
    '23': (('Walk to the calm corner', 'Ir al rincón de la calma'), ('Count to 10 at my seat', 'Contar hasta 10 en mi lugar')),
    '45': (('Talk it out now', 'Hablarlo ahora'), ('Cool down, talk later', 'Calmarse y hablar después')),
    '68': (('Walk away', 'Alejarse'), ('Get an adult to help', 'Pedir ayuda a un adulto')),
}
# Lee and Tee photographs in place of a drawn scene, where the picture matches the prompt. Zoom In also gives its starting crop.
SPARK = {('mon', 'k1'): 'class_breathe', ('mon', '23'): 'ff_hero', ('wed', 'k1'): ('sw_marker', '560 210 420 261')}
