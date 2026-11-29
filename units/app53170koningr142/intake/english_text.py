# -*- coding: utf-8 -*-
"""The English of Konin Gr.142, page by page (holding.py --english writes translation/doc<N>.yml from it).

Follows the editor's own translation of Kalisz Gr.414, the third copy of the act, where the text is the same (the
editor, 2026-11-29), with the termbase's renderings (field inspection for condescensio) and new English where these
copies differ. "demandata" is taken as one word ("ordered"): document 1 has a comma after it and before "alterius"."""

OPEN = 'pertaining to the estates of Łukom from antiquity'
PRESENT = ('on the Monday next after the Feast of All Saints in the year of the Lord one thousand seven hundred and seventy-one, '
           'in the presence of the Honourables and noblemen Cajetan Grabski, Antoni, father, and Konstanty, son, of the %s family, '
           'and Józef Jaroszewski, steward of Trąbczyn, and likewise of the General Authentic and Sworn Royal Court Summoner of the '
           'Realm, the Honest Joannes Bykierski of the village of Węgierce, proclaiming the present act.')
OFFICE = ('The below-named office, adhering to the Constitutions of the Realm sanctioned for executing condemnations or deliveries of '
          'possession of estates, at the request and official requisition of the Right Honourable Stanisław Ścibor Chełmski, heir of the '
          'estates of Łukomia with their appurtenances and prevailing by right, and on the production of the decrees, or rather %s '
          'of the outlawries with their publications: of the first, namely, on the Monday after the Feast of Saint Bartholomew the '
          'Apostle, on the disputed ground, in the year of the Lord 1761, and submitted for enrollment in the Konin municipal court '
          'records on the Wednesday after the Feast of Saint Matthew, Apostle and Evangelist, in the same year; then of the Tribunal '
          '%s for a field inspection, in the ordinary general sessions of the Crown Tribunal, on the Tuesday, the eve of the Feast of Saint '
          'Giles, Abbot, in the year of the Lord 1766, between the same Right Honourable Chełmski on the one part and the Right '
          'Honourable Antoni Prusimski, Starost of Niszczewice, on the other part, and others appearing for that decree, at Bydgoszcz, '
          'the matter of %s having been ordered before all else; of the second, on the Thursday after the Feast')
CROSS = ('of the Exaltation of the Holy Cross, in the year of the Lord 1767, in the ordinary general sessions of the Crown Tribunal at '
         'Poznań; and also of the Tribunal decree for a field inspection, in the ordinary general sessions of the Crown Tribunal, on the '
         'Monday after the Feast of the Visitation of the Most Glorious Virgin Mary, in the year of the Lord 1768, between the Right '
         'Honourable Stanisław Chełmski, heir of the estates of Łukomia, Łomowo and others, on the one part, and the Right Honourable')
THIRD = ('Antoni of Kolno Prusimski, Starost of Niszczewice, heir and possessor of the estates of Trąbczyn and others, on the other part, '
         'and others appearing for that same decree, issued at Bydgoszcz; of the third, finally, at the term of the field inspection, on '
         'the Monday after Cantate Sunday in the past year 1771, and submitted for enrollment in the Kalisz municipal court records on '
         'the Monday after the Feast of the Eleven Thousand Holy Virgins in the same year; at the suit of the above-named Right '
         'Honourable Stanisław Ścibor Chełmski, heir of the estates of Łukomia and others, against the Right Honourable Antoni '
         'Prusimski, heir of the estates of Trąbczyn and others, on account of contravention of the above-specified decrees, obtained '
         'and published according to the meaning of the Tribunal decrees, the same process being otherwise broader in itself.')
TENOR = ('As, after full conviction according to the meaning of the law, the above-mentioned office proceeded to the delivery of '
         'possession, of the following tenor:')
POLISH = ('First, there %s delivered to the Right Honourable His Worship Lord Chełmski the pine forest and woodland called Lusnia, and the '
          'olędry founded within it not very long ago, according to the description of the boundaries made by the heir of Trąbczyn, '
          'belonging to the said estates of Łukomia from antiquity, now called Olędry by the settlers. And that is, first, a '
          'cottage is delivered, erected for the dispensing of drinks, with a new stable, without a master. Also delivered are the following '
          'olędry, namely: Michał %s, Henryk Bedka, Jan Tulka, Krystyan Tulka, Bogusław Zelmer, Samuel %s, Bogusław Effthman, '
          'Krzysztofowa Kulawa, Maciej Klinczpor the shepherd, Brudzewski, Antoni Pisarz, Wawrzyniec Wetner.')

PAGES = {
 '0105_a1': '\n\n'.join([
    'Done in the woodland, or rather the pine forest called Lusnia, ' + OPEN + ', now possessed by the olędry to be specified below, '
    'and in the house situated there, ' + PRESENT % 'Fulwarski',
    OFFICE % ('of the penalties', 'decree', 'demarcating the estates of Łukom from the estates of Trąbczyn') + ' ' + CROSS,
    '[Written by the receiving office:]',
    '1771, the Monday after the Feast of Saint Andrew\n\nKonin, R. O.']),
 '0105_a2': '\n\n'.join([
    THIRD,
    '[Translator\'s note: The clerk first wrote "in the present year", struck out "present" and wrote "past" above it, and changed the last '
    'figure of the year. The copy of this act entered at Kalisz has "in the past year 1770", and the decree of the boundary commission of 1775 gives 1770.]',
    TENOR,
    POLISH % ('is', 'Kinos', 'Frynderberk'),
    'Which delivery of possession having thus been completed, no one contesting it, and the inventory having been drawn up, [the office] left '
    'the same Right Honourable Chełmski in peaceful possession of the same lands, won by force of the document in the legal process; and to the above-named '
    'olędry, as possessing land of the estates of Łukom, that obedience to the Right Honourable']),
 '0105_b1': '\n\n'.join([
    'Chełmski was to be rendered, it declared and enjoined, by virtue of the present delivery of possession.',
    'Wawrzyniec Wstowski, General Sworn Commissioner of the Voivodeships of Poznań and Kalisz, by his own hand',
    '[Written by the receiving office:]',
    'Presented to the office and present records of the Konin municipal court, for enrollment, and for entering and inserting in these records, is the act of '
    'the delivery of possession of the Lusnia pine forest, possessed by the olędry, on behalf of the Right Honourable Chełmski, heir of the '
    'estates of Łukom, issued by the below-named office, of the following tenor: Let it be inserted. But the original of the same official act has '
    'been left here with the present records.',
    'Monday next after the Feast of Saint Andrew the Apostle, in the year of the Lord 1771.']),
 '0105_b2': 'Delivery of possession, carried out',
 '0105_c1': '\n\n'.join([
    'Done in the woodland, or rather the pine forest called Lusnia, ' + OPEN + ', possessed by the olędry to be specified below, '
    'and in the act situated there, ' + PRESENT % 'Fulwierski',
    '[Translator\'s note: "act situated there" (Actaque ibidem sitta): the other copies have Casaque, "and in the house situated there".]',
    OFFICE % ('the penalty', 'decree', 'disregarding the estates of Łukom with the estates of Trąbczyn'),
    '[Translator\'s note: "disregarding" (dissimulari): the other copies have dislimitari, "demarcating".]']),
 '0105_c2': '\n\n'.join([
    CROSS + ' ' + THIRD,
    '[Translator\'s note: The last figure of the year is written over another. The copy of this act entered at Kalisz and the decree of the boundary commission of 1775 have 1770.]',
    TENOR,
    POLISH % ('are', 'Kines', 'Frinderberg')]),
 '0105_d1': '\n\n'.join([
    'Which delivery of possession having thus been completed, no one contesting it, and the inventory having been drawn up, [the office] left[?] '
    'the same Right Honourable Chełmski in peaceful possession of the same lands, won by force of the document in the legal process; and to the above-named '
    'olędry, as possessing land of the estates of Łukom, that obedience to the Right Honourable Chełmski was to be rendered, it declared and '
    'enjoined, by virtue of the present delivery of possession.',
    'Marcin Starza S[?]arnawski, Commissioner and Sworn Subdelegate of the Kalisz Municipal Court, by his own hand',
    '[Written by the receiving office:]',
    'Presented to the office and present records of the Konin municipal court, for enrollment, and for entering and inserting in these records, is the act of '
    'the delivery of possession of the Lusnia pine forest, possessed by the olędry, on behalf of the Right Honourable Chełmski, heir of the '
    'estates of Łukom, issued by the below-named office, of the following tenor: Let it be inserted. The original of the same official act has '
    'been left here with the present records.',
    'Monday next after the Feast of Saint Andrew the Apostle, in the year of the Lord 1771.']),
}
