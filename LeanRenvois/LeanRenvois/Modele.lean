/-!
# Modèle des renvois du Code du travail

Un article a une liste de versions. Chaque version a une date de début, une date de fin
(exclue) et un état, tels que la base LEGI de la DILA les publie. Les dates sont des
entiers `AAAAMMJJ`.

Un renvoi est *cassé* à la date `d` si l'article qui cite est en vigueur à `d`
et si l'article cité ne l'est pas (ou n'existe pas dans la base).
-/
namespace Renvois

inductive Etat where
  | vigueur | abroge | transfere | modifie | annule | perime | autre
  deriving DecidableEq, Repr

structure Version where
  debut : Nat
  fin   : Nat
  etat  : Etat
  deriving DecidableEq, Repr

structure Article where
  code     : String
  num      : String
  versions : List Version
  deriving Repr

/-- Une version couvre la date `d` et n'est ni abrogée, ni annulée, ni transférée. -/
def Version.vivante (v : Version) (d : Nat) : Bool :=
  decide (v.debut ≤ d) && decide (d < v.fin) &&
  (v.etat == .vigueur || v.etat == .modifie)

def Article.enVigueur (a : Article) (d : Nat) : Bool :=
  a.versions.any (·.vivante d)

structure Renvoi where
  source : Article
  cible  : Option Article   -- `none` : numéro absent de la base LEGI
  deriving Repr

def Renvoi.casse (r : Renvoi) (d : Nat) : Bool :=
  r.source.enVigueur d &&
  match r.cible with
  | none   => true
  | some c => !c.enVigueur d

/-- Une version de l'article cible et ses subdivisions, y compris celles abrogées. -/
structure VersionSubdivision where
  version : Version
  subdivisions : List String
  abrogees : List String
  deriving Repr

structure CibleSubdivision where
  code : String
  num : String
  versions : List VersionSubdivision
  deriving Repr

structure RenvoiSubdivision where
  source : Article
  cible : CibleSubdivision
  subdivision : String
  deriving Repr

/-- Une subdivision manque si son libellé est absent ou explicitement abrogé. -/
def RenvoiSubdivision.casse (r : RenvoiSubdivision) (d : Nat) : Bool :=
  r.source.enVigueur d && r.cible.versions.any (fun v =>
    v.version.vivante d &&
    (!v.subdivisions.contains r.subdivision || v.abrogees.contains r.subdivision))

/-- La date de référence du corpus. -/
def dateRef : Nat := 20261203

end Renvois
