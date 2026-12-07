La section suivante décrit les différentes étapes d'une chaîne d'émission et de réception. La figure [ref:a_sdr_sender] montre à titre d'exemple un émetteur SDR pour la communication vocale. Dans un premier temps, le signal du microphone est numérisé par un convertisseur analogique-numérique. Le signal numérique est ensuite compressé par un codeur de source afin de réduire la bande passante requise. Dans l'étape suivante, un codeur de canal ajoute délibérément de la redondance au signal compressé, permettant ainsi la détection et la correction des erreurs de transmission. Les données codées sont finalement converties en symboles par un mappeur, puis modulées par un modulateur I/Q. La chaîne d'émission se termine par un amplificateur de puissance et l'antenne, par laquelle le signal est rayonné.

<margin>
[picture:1062:a_sdr_sender:Émetteur SDR pour la communication vocale]
</margin>

<indepth>
**FPGA**
désigne un circuit intégré nommé **F**ield **P**rogrammable **G**ate **A**rray. Il s'agit d'un composant matériel programmable.
</indepth>

Les blocs surlignés en bleu dans la figure [ref:a_sdr_sender] représentent les étapes de traitement du signal, qui peuvent par exemple être implémentées de manière purement logicielle ou à l'aide d'un FPGA. L'ordre de ces étapes de traitement est toujours le suivant pour un émetteur et doit être bien mémorisé pour les questions d'examen :

1. Codeur de source : compresser les données
2. Codeur de canal : ajouter de la redondance pour la détection et la correction d'erreurs
3. Mappeur : mapper les données binaires sur des symboles, par exemple l'amplitude et la phase pour la QAM

[question:AF626]
[question:AF627]

---

Pour un récepteur, le processus fonctionne à l'inverse : l'antenne reçoit le signal, qui est amplifié par un amplificateur de puissance. Ensuite, la démodulation est effectuée par un démodulateur I/Q pour extraire les symboles. Le dé-mappeur réassocie ces symboles aux données binaires d'origine. Puis, le décodeur de canal prend en charge la tâche de détecter et de corriger les erreurs qui auraient pu survenir pendant la transmission. Enfin, le décodeur de source décompresse les données pour restaurer le signal d'origine, qui est ensuite reconverti en un signal analogique par un convertisseur D/A et peut par exemple être envoyé vers un haut-parleur via un amplificateur.

Nous résumons le traitement numérique du signal dans le récepteur en trois étapes :

1. Dé-mappeur : mapper les symboles sur les données binaires
2. Décodeur de canal : détecter et corriger les erreurs
3. Décodeur de source : décompresser les données

<margin>
[picture:1063:a_sdr_empfänger:Récepteur SDR pour la communication vocale]
</margin>

[question:AF628]
[question:AF629]