import LeanRenvois.Modele
namespace Renvois.ReperesV2
open Renvois

/-- D1251-33 → D1251-33 3° -/
theorem v0000_D1251_33__D1251_33 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D1251-33", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "D1251-33", versions := [⟨⟨20080501, 29990101, .vigueur⟩, [], []⟩] }, "3°"⟩ dateRef = true := by decide

/-- D8233-2 → D8233-1 4° -/
theorem v0001_D8233_2__D8233_1 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D8233-2", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "D8233-1", versions := [⟨⟨20150501, 29990101, .vigueur⟩, ["1°", "2°", "3°"], []⟩] }, "4°"⟩ dateRef = true := by decide

/-- L2254-2 → L2253-1 1° I -/
theorem v0002_L2254_2__L2253_1 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "L2254-2", versions := [⟨20160810, 20170924, .modifie⟩, ⟨20170924, 20180401, .modifie⟩, ⟨20180401, 20190101, .modifie⟩, ⟨20190101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L2253-1", versions := [⟨⟨20180401, 29990101, .vigueur⟩, ["1°", "2°", "3°", "4°", "5°", "6°", "7°", "8°", "9°", "10°", "11°", "12°", "13°"], []⟩] }, "I/1°"⟩ dateRef = true := by decide

/-- D3335-3 → L3323-2 2° -/
theorem v0003_D3335_3__L3323_2 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D3335-3", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L3323-2", versions := [⟨⟨20190524, 29990101, .vigueur⟩, ["1°", "2°"], ["2°"]⟩] }, "2°"⟩ dateRef = true := by decide

/-- D3324-34 → L3323-2 2° -/
theorem v0004_D3324_34__L3323_2 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D3324-34", versions := [⟨20080501, 20130731, .modifie⟩, ⟨20130731, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L3323-2", versions := [⟨⟨20190524, 29990101, .vigueur⟩, ["1°", "2°"], ["2°"]⟩] }, "2°"⟩ dateRef = true := by decide

/-- D3324-43 → L3323-2 2° -/
theorem v0005_D3324_43__L3323_2 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D3324-43", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L3323-2", versions := [⟨⟨20190524, 29990101, .vigueur⟩, ["1°", "2°"], ["2°"]⟩] }, "2°"⟩ dateRef = true := by decide

/-- R4741-1-1 → L4161-1 2° V -/
theorem v0006_R4741_1_1__L4161_1 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R4741-1-1", versions := [⟨20120201, 20150101, .modifie⟩, ⟨20150101, 20160101, .modifie⟩, ⟨20160101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L4161-1", versions := [⟨⟨20171001, 29990101, .vigueur⟩, ["I", "I/1°", "I/2°", "I/3°", "II"], []⟩] }, "V/2°"⟩ dateRef = true := by decide

/-- L4162-5 → L4162-4 1° I -/
theorem v0007_L4162_5__L4162_4 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "L4162-5", versions := [⟨20150101, 20190101, .modifie⟩, ⟨20190101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L4162-4", versions := [⟨⟨20190101, 29990101, .vigueur⟩, ["I", "II", "III", "IV", "V"], []⟩] }, "I/1°"⟩ dateRef = true := by decide

/-- R5123-12 → L5123-2 2° -/
theorem v0008_R5123_12__L5123_2 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R5123-12", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L5123-2", versions := [⟨⟨20120101, 29990101, .vigueur⟩, ["1°", "3°", "4°", "2°"], ["2°"]⟩] }, "2°"⟩ dateRef = true := by decide

/-- D5213-91 → L5213-2-1 IV -/
theorem v0009_D5213_91__L5213_2_1 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D5213-91", versions := [⟨20170101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L5213-2-1", versions := [⟨⟨20250101, 29990101, .vigueur⟩, ["I", "II", "III"], []⟩] }, "IV"⟩ dateRef = true := by decide

/-- R5522-66 → L5522-23 1° -/
theorem v0010_R5522_66__L5522_23 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R5522-66", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L5522-23", versions := [⟨⟨20180101, 29990101, .vigueur⟩, [], []⟩] }, "1°"⟩ dateRef = true := by decide

/-- R5522-71 → L5522-23 2° -/
theorem v0011_R5522_71__L5522_23 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R5522-71", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L5522-23", versions := [⟨⟨20180101, 29990101, .vigueur⟩, [], []⟩] }, "2°"⟩ dateRef = true := by decide

/-- R5522-80 → L5522-23 2° -/
theorem v0012_R5522_80__L5522_23 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R5522-80", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L5522-23", versions := [⟨⟨20180101, 29990101, .vigueur⟩, [], []⟩] }, "2°"⟩ dateRef = true := by decide

/-- R6211-6 → L6123-1 3° -/
theorem v0013_R6211_6__L6123_1 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R6211-6", versions := [⟨20080501, 20140828, .modifie⟩, ⟨20140828, 20190101, .modifie⟩, ⟨20190101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L6123-1", versions := [⟨⟨20260101, 29990101, .vigueur⟩, ["I", "I/1°", "I/2°", "II", "III"], []⟩] }, "3°"⟩ dateRef = true := by decide

/-- D6241-27 → L6131-4 1° II -/
theorem v0014_D6241_27__L6131_4 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D6241-27", versions := [⟨20230717, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L6131-4", versions := [⟨⟨20220101, 29990101, .vigueur⟩, ["I", "II"], []⟩] }, "II/1°"⟩ dateRef = true := by decide

/-- R6331-46 → L6331-6 5° -/
theorem v0015_R6331_46__L6331_6 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R6331-46", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "L6331-6", versions := [⟨⟨20220101, 29990101, .vigueur⟩, [], []⟩] }, "5°"⟩ dateRef = true := by decide

/-- R1233-9 → R1233-6 1° -/
theorem v0016_R1233_9__R1233_6 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R1233-9", versions := [⟨20080501, 20100215, .modifie⟩, ⟨20100215, 20130629, .modifie⟩, ⟨20130629, 20180101, .modifie⟩, ⟨20180101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "R1233-6", versions := [⟨⟨20130629, 29990101, .vigueur⟩, [], []⟩] }, "1°"⟩ dateRef = true := by decide

/-- R2312-50 → R2312-51 1° -/
theorem v0017_R2312_50__R2312_51 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R2312-50", versions := [⟨20180101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "R2312-51", versions := [⟨⟨20180101, 29990101, .vigueur⟩, [], []⟩] }, "1°"⟩ dateRef = true := by decide

/-- R4451-58 → R4451-64 I -/
theorem v0018_R4451_58__R4451_64 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R4451-58", versions := [⟨20100705, 20180701, .modifie⟩, ⟨20180701, 20210821, .modifie⟩, ⟨20210821, 20251229, .modifie⟩, ⟨20251229, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "R4451-64", versions := [⟨⟨20251229, 29990101, .vigueur⟩, ["1°", "2°", "3°"], []⟩] }, "I"⟩ dateRef = true := by decide

/-- R4451-111 → R4451-64 I -/
theorem v0019_R4451_111__R4451_64 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R4451-111", versions := [⟨20100705, 20180701, .modifie⟩, ⟨20180701, 20230623, .modifie⟩, ⟨20230623, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "R4451-64", versions := [⟨⟨20251229, 29990101, .vigueur⟩, ["1°", "2°", "3°"], []⟩] }, "I"⟩ dateRef = true := by decide

/-- R7122-16 → R4622-1  -/
theorem v0020_R7122_16__R4622_1 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R7122-16", versions := [⟨20080501, 20110826, .modifie⟩, ⟨20110826, 20191001, .modifie⟩, ⟨20191001, 20240701, .modifie⟩, ⟨20240701, 29990101, .vigueur⟩] }, none⟩ dateRef = true := by decide

/-- R5523-15-43 → R5132-18-1  -/
theorem v0021_R5523_15_43__R5132_18_1 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R5523-15-43", versions := [⟨20241206, 29990101, .vigueur⟩] }, none⟩ dateRef = true := by decide

/-- D4163-30-3 → R6123-25 3° -/
theorem v0022_D4163_30_3__R6123_25 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "D4163-30-3", versions := [⟨20230901, 20270101, .vigueur⟩, ⟨20270101, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "R6123-25", versions := [⟨⟨20260201, 20270101, .vigueur⟩, [], []⟩] }, "3°"⟩ dateRef = true := by decide

/-- R8242-2 → R8242-1 4° -/
theorem v0023_R8242_2__R8242_1 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R8242-2", versions := [⟨20080501, 29990101, .vigueur⟩] }, { code := "Code du travail", num := "R8242-1", versions := [⟨⟨20151024, 29990101, .vigueur⟩, ["1°", "2°", "3°"], []⟩] }, "4°"⟩ dateRef = true := by decide

/-- R4524-1 → 104-8  -/
theorem v0024_R4524_1__104_8 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R4524-1", versions := [⟨20080501, 29990101, .vigueur⟩] }, some { code := "Code minier", num := "104-8", versions := [⟨20030104, 20110301, .abroge⟩] }⟩ dateRef = true := by decide

/-- R1457-1 → 355  -/
theorem v0025_R1457_1__355 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R1457-1", versions := [⟨20080501, 29990101, .vigueur⟩] }, some { code := "Code de procédure civile", num := "355", versions := [⟨19760101, 20070101, .modifie⟩, ⟨20070101, 20170511, .abroge⟩] }⟩ dateRef = true := by decide

/-- L3253-23 → 89  -/
theorem v0026_L3253_23__89 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "L3253-23", versions := [⟨20080501, 20160810, .modifie⟩, ⟨20160810, 20220101, .modifie⟩, ⟨20220101, 29990101, .vigueur⟩] }, some { code := "Code du domaine public fluvial et de la navigation intérieure", num := "89", versions := [⟨19561016, 20060324, .modifie⟩, ⟨20060324, 20101201, .abroge⟩] }⟩ dateRef = true := by decide

/-- R3261-13-1 → L224-7 III -/
theorem v0027_R3261_13_1__L224_7 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R3261-13-1", versions := [⟨20200511, 20211119, .modifie⟩, ⟨20211119, 29990101, .vigueur⟩] }, { code := "Code de l'environnement", num := "L224-7", versions := [⟨⟨20250301, 29990101, .vigueur⟩, ["I", "II", "II/1°", "II/2°", "II/3°", "IV", "IV/1°", "IV/2°", "IV/3°", "V", "III"], ["III"]⟩] }, "III"⟩ dateRef = true := by decide

/-- R3423-12 → L224-7 III -/
theorem v0028_R3423_12__L224_7 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "R3423-12", versions := [⟨20200511, 20211119, .modifie⟩, ⟨20211119, 29990101, .vigueur⟩] }, { code := "Code de l'environnement", num := "L224-7", versions := [⟨⟨20250301, 29990101, .vigueur⟩, ["I", "II", "II/1°", "II/2°", "II/3°", "IV", "IV/1°", "IV/2°", "IV/3°", "V", "III"], ["III"]⟩] }, "III"⟩ dateRef = true := by decide

/-- L6241-1 → L422-4 II -/
theorem v0029_L6241_1__L422_4 :
    RenvoiSubdivision.casse ⟨{ code := "Code du travail", num := "L6241-1", versions := [⟨20080501, 20140101, .modifie⟩, ⟨20140101, 20190101, .modifie⟩, ⟨20190101, 20220101, .modifie⟩, ⟨20220101, 20250216, .modifie⟩, ⟨20220101, 20211231, .annule⟩, ⟨20250216, 20260221, .modifie⟩, ⟨20260221, 29990101, .vigueur⟩] }, { code := "Code de la construction et de l'habitation.", num := "L422-4", versions := [⟨⟨20181125, 29990101, .vigueur⟩, [], []⟩] }, "II"⟩ dateRef = true := by decide

/-- R7122-16 → R312-4  -/
theorem v0030_R7122_16__R312_4 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R7122-16", versions := [⟨20080501, 20110826, .modifie⟩, ⟨20110826, 20191001, .modifie⟩, ⟨20191001, 20240701, .modifie⟩, ⟨20240701, 29990101, .vigueur⟩] }, some { code := "Code de la sécurité sociale.", num := "R312-4", versions := [⟨19851221, 20170506, .abroge⟩] }⟩ dateRef = true := by decide

/-- L1233-58 → L2325-35  -/
theorem v0031_L1233_58__L2325_35 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "L1233-58", versions := [⟨20080501, 20120324, .modifie⟩, ⟨20120324, 20130701, .modifie⟩, ⟨20130701, 20140701, .modifie⟩, ⟨20140701, 20140628, .annule⟩, ⟨20140701, 20150808, .modifie⟩, ⟨20150808, 20160101, .modifie⟩, ⟨20160101, 20180101, .modifie⟩, ⟨20180101, 20171222, .annule⟩, ⟨20180101, 29990101, .vigueur⟩] }, some { code := "Code du travail", num := "L2325-35", versions := [⟨20080501, 20090514, .modifie⟩, ⟨20090514, 20120324, .modifie⟩, ⟨20120324, 20130701, .modifie⟩, ⟨20130701, 20140402, .modifie⟩, ⟨20140402, 20160101, .modifie⟩, ⟨20160101, 20160810, .modifie⟩, ⟨20160810, 20180101, .abroge⟩] }⟩ dateRef = true := by decide

/-- L1233-58 → L4614-12-1  -/
theorem v0032_L1233_58__L4614_12_1 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "L1233-58", versions := [⟨20080501, 20120324, .modifie⟩, ⟨20120324, 20130701, .modifie⟩, ⟨20130701, 20140701, .modifie⟩, ⟨20140701, 20140628, .annule⟩, ⟨20140701, 20150808, .modifie⟩, ⟨20150808, 20160101, .modifie⟩, ⟨20160101, 20180101, .modifie⟩, ⟨20180101, 20171222, .annule⟩, ⟨20180101, 29990101, .vigueur⟩] }, some { code := "Code du travail", num := "L4614-12-1", versions := [⟨20130701, 20160101, .modifie⟩, ⟨20160101, 20180101, .abroge⟩] }⟩ dateRef = true := by decide

/-- D5213-91 → L323-8-6-1  -/
theorem v0033_D5213_91__L323_8_6_1 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "D5213-91", versions := [⟨20170101, 29990101, .vigueur⟩] }, some { code := "Code du travail", num := "L323-8-6-1", versions := [⟨20060101, 20100301, .modifie⟩, ⟨20100301, 20100501, .modifie⟩, ⟨20100501, 20110701, .modifie⟩, ⟨20110701, 20110731, .modifie⟩, ⟨20110731, 20160422, .modifie⟩, ⟨20160422, 20170302, .modifie⟩, ⟨20170302, 20200101, .abroge⟩, ⟨20200101, 20190808, .annule⟩] }⟩ dateRef = true := by decide

/-- R5212-2-3 → L5212-5-1  -/
theorem v0034_R5212_2_3__L5212_5_1 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R5212-2-3", versions := [⟨20161028, 29990101, .vigueur⟩] }, some { code := "Code du travail", num := "L5212-5-1", versions := [⟨20160101, 20200101, .abroge⟩, ⟨20200101, 20190823, .annule⟩, ⟨20200101, 20190524, .annule⟩] }⟩ dateRef = true := by decide

/-- R5213-9 → D526  -/
theorem v0035_R5213_9__D526 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R5213-9", versions := [⟨20080501, 20200207, .modifie⟩, ⟨20200207, 29990101, .vigueur⟩] }, some { code := "Code des pensions militaires d'invalidité et des victimes de la guerre", num := "D526", versions := [⟨19510428, 20040327, .modifie⟩, ⟨20040327, 20050929, .modifie⟩, ⟨20050929, 20170101, .abroge⟩] }⟩ dateRef = true := by decide

/-- R5221-3 → L313-17  -/
theorem v0036_R5221_3__L313_17 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R5221-3", versions := [⟨20080501, 20090601, .modifie⟩, ⟨20090601, 20110908, .modifie⟩, ⟨20110908, 20140822, .modifie⟩, ⟨20140822, 20161101, .modifie⟩, ⟨20161101, 20190101, .modifie⟩, ⟨20190101, 20190301, .modifie⟩, ⟨20190301, 20210401, .modifie⟩, ⟨20210401, 20210501, .modifie⟩, ⟨20210501, 20210401, .annule⟩, ⟨20210501, 29990101, .vigueur⟩] }, some { code := "Code de l'entrée et du séjour des étrangers et du droit d'asile", num := "L313-17", versions := [⟨20161101, 20190301, .modifie⟩, ⟨20190301, 20210501, .abroge⟩] }⟩ dateRef = true := by decide

/-- R5423-3 → L524-5  -/
theorem v0037_R5423_3__L524_5 :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R5423-3", versions := [⟨20080501, 20190901, .modifie⟩, ⟨20190901, 20191101, .modifie⟩, ⟨20191101, 20220617, .modifie⟩, ⟨20220617, 29990101, .vigueur⟩] }, some { code := "Code de la sécurité sociale", num := "L524-5", versions := [⟨20060324, 20090601, .abroge⟩] }⟩ dateRef = true := by decide

/-- R8124-15 → 25 bis  -/
theorem v0038_R8124_15__25_bis :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R8124-15", versions := [⟨20170415, 29990101, .vigueur⟩] }, some { code := "Loi n° 83-634 du 13 juillet 1983", num := "25 bis", versions := [⟨20160422, 20220301, .abroge⟩] }⟩ dateRef = true := by decide

/-- R8124-16 → 25 ter  -/
theorem v0039_R8124_16__25_ter :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R8124-16", versions := [⟨20170415, 29990101, .vigueur⟩] }, some { code := "Loi n° 83-634 du 13 juillet 1983", num := "25 ter", versions := [⟨20160422, 20200201, .modifie⟩, ⟨20200201, 20220301, .abroge⟩] }⟩ dateRef = true := by decide

/-- R8124-17 → 25 septies  -/
theorem v0040_R8124_17__25_septies :
    Renvoi.casse ⟨{ code := "Code du travail", num := "R8124-17", versions := [⟨20170415, 29990101, .vigueur⟩] }, some { code := "Loi n° 83-634 du 13 juillet 1983", num := "25 septies", versions := [⟨20160422, 20200201, .modifie⟩, ⟨20200201, 20200201, .modifie⟩, ⟨20200201, 20220301, .abroge⟩, ⟨20230101, 20220301, .annule⟩] }⟩ dateRef = true := by decide

end Renvois.ReperesV2
